#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
91秒手 ERP 售后页：精确命中指定订单号并稳定进入详情页。

能力：
1) 优先按订单号精确定位售后订单行
2) Chrome 内 JS 定位 + macOS Quartz 原生点击
3) 点击后自动验证是否真正进入详情页
4) 若未进入，自动按多种策略重试（标题区 / 订单号区 / 行内偏移点）
5) 成功后自动截图并打开截图文件夹

前提：
- Google Chrome 已登录 ERP
- 系统已给终端/宿主进程“辅助功能”权限（Accessibility）
- Chrome 缩放建议保持 100%
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from Quartz.CoreGraphics import (
    CGEventCreateMouseEvent,
    CGEventPost,
    kCGEventLeftMouseDown,
    kCGEventLeftMouseUp,
    kCGEventMouseMoved,
    kCGHIDEventTap,
    kCGMouseButtonLeft,
)

LIST_URL_PREFIX = "https://erp.91miaoshou.com/purchase/after_sale_order"
DEFAULT_TARGET_TEXT = "Giày thể thao trẻ em mùa thu mới nhất"
DEFAULT_TARGET_INDEX = 5
SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "browser_output" / "erp_after_sale_screenshots"


def osa(script: str) -> str:
    return subprocess.check_output(["osascript", "-e", script], text=True).strip()


def chrome_exec_js_in_front(js: str) -> str:
    script = f'''
    tell application "Google Chrome"
      if (count of windows) = 0 then return "NO_CHROME_WINDOW"
      return execute active tab of front window javascript {json.dumps(js)}
    end tell
    '''
    return osa(script)


def chrome_focus_tab_by_url_prefix(url_prefix: str) -> None:
    script = f'''
    tell application "Google Chrome"
      repeat with w in windows
        set ti to 0
        repeat with t in tabs of w
          set ti to ti + 1
          if URL of t starts with "{url_prefix}" then
            set active tab index of w to ti
            set index of w to 1
            activate
            return "OK"
          end if
        end repeat
      end repeat
      return "TAB_NOT_FOUND"
    end tell
    '''
    result = osa(script)
    if result != "OK":
        raise RuntimeError("未找到 ERP 售后列表页标签")


def current_url() -> str:
    return osa('tell application "Google Chrome" to return URL of active tab of front window')


def native_click(x: float, y: float) -> None:
    pt = (x, y)
    for event_type in (kCGEventMouseMoved, kCGEventLeftMouseDown, kCGEventLeftMouseUp):
        event = CGEventCreateMouseEvent(None, event_type, pt, kCGMouseButtonLeft)
        CGEventPost(kCGHIDEventTap, event)
        time.sleep(0.06)


def shell_quote(value: str) -> str:
    return "'" + value.replace("'", "'\\''") + "'"


def open_path(path: Path) -> None:
    subprocess.run(["open", str(path)], check=False)


def take_screenshot(order_no: str) -> Path:
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_order = "".join(ch for ch in order_no if ch.isalnum() or ch in ("-", "_")) or "unknown"
    output = SCREENSHOT_DIR / f"after_sale_{safe_order}_{stamp}.png"
    subprocess.run(["screencapture", "-x", str(output)], check=True)
    return output


def build_locator_js(order_no: Optional[str], target_text: str, target_index: int) -> str:
    order_no_json = json.dumps(order_no) if order_no else "null"
    target_text_json = json.dumps(target_text)
    return f"""
    (function() {{
      const rows = [...document.querySelectorAll('.package-virtual-table__row-wrapper')];
      const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
      const orderNo = {order_no_json};
      const targetText = {target_text_json};
      const targetIndex = {target_index};
      const chromeTop = window.outerHeight - window.innerHeight;

      function pointOf(el, mode) {{
        if (!el) return null;
        const r = el.getBoundingClientRect();
        let x = r.left + r.width / 2;
        let y = r.top + r.height / 2;
        if (mode === 'leftish') x = r.left + Math.min(28, Math.max(12, r.width * 0.18));
        if (mode === 'rightish') x = r.right - Math.min(28, Math.max(12, r.width * 0.18));
        return {{
          x: window.screenX + x,
          y: window.screenY + chromeTop + y,
          rect: {{ left: r.left, top: r.top, width: r.width, height: r.height }},
          text: norm(el.innerText || el.textContent || ''),
          mode: mode || 'center'
        }};
      }}

      const matches = rows.map((row, idx) => {{
        const title = row.querySelector('a.goods-title-text.pro-link');
        const orderLink = row.querySelector('.order-number .link, .order-number a, a.link');
        const rowText = norm(row.innerText || '');
        const titleText = norm(title && (title.innerText || title.textContent || ''));
        const orderText = norm(orderLink && (orderLink.innerText || orderLink.textContent || ''));
        return {{ idx, row, title, orderLink, rowText, titleText, orderText }};
      }});

      let target = null;
      let matchMode = null;

      if (orderNo) {{
        target = matches.find(item => item.rowText.includes(orderNo) || item.orderText.includes(orderNo)) || null;
        matchMode = target ? 'order_no' : null;
      }}

      if (!target) {{
        const titleHits = matches.filter(item => item.titleText === targetText || item.titleText.includes(targetText));
        target = titleHits[targetIndex - 1] || null;
        matchMode = target ? 'title_fallback' : null;
      }}

      if (!target) {{
        const longTitles = matches.filter(item => item.titleText.length > 20);
        target = longTitles[targetIndex - 1] || null;
        matchMode = target ? 'long_title_fallback' : null;
      }}

      if (!target) {{
        return JSON.stringify({{ error: 'TARGET_NOT_FOUND', orderNo, totalRows: rows.length }});
      }}

      target.row.scrollIntoView({{ block: 'center', inline: 'center' }});

      return JSON.stringify({{
        url: location.href,
        matchMode,
        rowIndex: target.idx,
        orderNo,
        titleText: target.titleText,
        orderText: target.orderText,
        rowText: target.rowText.slice(0, 800),
        titlePoint: pointOf(target.title, 'center'),
        orderPoint: pointOf(target.orderLink, 'center'),
        rowLeftPoint: pointOf(target.row, 'leftish'),
        rowRightPoint: pointOf(target.row, 'rightish')
      }});
    }})();
    """


def get_target_points(order_no: Optional[str], target_text: str, target_index: int) -> Dict[str, Any]:
    raw = chrome_exec_js_in_front(build_locator_js(order_no, target_text, target_index))
    data = json.loads(raw)
    if data.get("error"):
        raise RuntimeError(f"定位目标失败: {data}")
    return data


def verify_detail_page(before_url: str, order_no: Optional[str], timeout: float = 6.0) -> Dict[str, Any]:
    deadline = time.time() + timeout
    last: Dict[str, Any] = {"ok": False, "reason": "timeout", "url": before_url}
    order_no_json = json.dumps(order_no) if order_no else "null"
    js = f"""
    (function() {{
      const orderNo = {order_no_json};
      const text = (document.body && document.body.innerText || '').replace(/\\s+/g, ' ').trim();
      const url = location.href;
      const title = document.title || '';
      const isList = url.startsWith({json.dumps(LIST_URL_PREFIX)});
      const detailKeyword = /详情|售后单|订单详情|After Sale|after_sale|refund|return/i.test(text + ' ' + title + ' ' + url);
      const hasOrder = orderNo ? text.includes(orderNo) : false;
      const ok = (!isList && (detailKeyword || hasOrder)) || (!isList && url !== {json.dumps(before_url)});
      return JSON.stringify({{ ok, url, title, isList, hasOrder, detailKeyword }});
    }})();
    """
    while time.time() < deadline:
        time.sleep(0.5)
        try:
            raw = chrome_exec_js_in_front(js)
            last = json.loads(raw)
        except Exception:
            try:
                last = {"ok": False, "reason": "js_failed", "url": current_url()}
            except Exception:
                last = {"ok": False, "reason": "url_failed", "url": before_url}
        if last.get("ok"):
            return last
    return last


def click_with_retries(before_url: str, target: Dict[str, Any], order_no: Optional[str], verify_timeout: float) -> Dict[str, Any]:
    strategies: List[Dict[str, Any]] = []
    if target.get("titlePoint"):
        strategies.append({"name": "title", "point": target["titlePoint"]})
    if target.get("orderPoint"):
        strategies.append({"name": "order_no", "point": target["orderPoint"]})
    if target.get("rowLeftPoint"):
        strategies.append({"name": "row_left", "point": target["rowLeftPoint"]})
    if target.get("rowRightPoint"):
        strategies.append({"name": "row_right", "point": target["rowRightPoint"]})

    attempts: List[Dict[str, Any]] = []
    for item in strategies:
        point = item["point"]
        native_click(point["x"], point["y"])
        verify = verify_detail_page(before_url, order_no, timeout=verify_timeout)
        attempt = {
            "strategy": item["name"],
            "point": point,
            "verify": verify,
            "success": bool(verify.get("ok")),
        }
        attempts.append(attempt)
        if attempt["success"]:
            return {"success": True, "attempts": attempts, "final": verify}
    return {"success": False, "attempts": attempts, "final": attempts[-1]["verify"] if attempts else {"ok": False, "reason": "no_strategy"}}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="91秒手 ERP 售后订单详情自动进入脚本")
    parser.add_argument("--order-no", help="要精确命中的售后订单号")
    parser.add_argument("--target-text", default=DEFAULT_TARGET_TEXT, help="未提供订单号时的标题兜底匹配文本")
    parser.add_argument("--target-index", type=int, default=DEFAULT_TARGET_INDEX, help="未提供订单号时的第 N 个标题兜底")
    parser.add_argument("--verify-timeout", type=float, default=6.0, help="每次点击后的详情页验证超时秒数")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    chrome_focus_tab_by_url_prefix(LIST_URL_PREFIX)
    before = current_url()
    target = get_target_points(args.order_no, args.target_text, args.target_index)
    result = click_with_retries(before, target, args.order_no, args.verify_timeout)

    screenshot_path = None
    if result["success"]:
        order_no_for_name = args.order_no or target.get("orderText") or "fallback"
        screenshot_path = take_screenshot(order_no_for_name)
        open_path(SCREENSHOT_DIR)

    payload = {
        "before": before,
        "located": {
            "matchMode": target.get("matchMode"),
            "rowIndex": target.get("rowIndex"),
            "orderText": target.get("orderText"),
            "titleText": target.get("titleText"),
        },
        "success": result["success"],
        "final": result["final"],
        "attempts": result["attempts"],
        "screenshot": str(screenshot_path) if screenshot_path else None,
        "screenshotDir": str(SCREENSHOT_DIR),
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if result["success"] else 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
