#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
91秒手 ERP 售后页：稳定进入“第5个售后订单标题”所在详情。

方案：
1) 用 Chrome AppleScript 在已登录标签页内定位目标标题所在行
2) scrollIntoView 到视口中央，计算元素屏幕坐标
3) 用 macOS Quartz 发送原生鼠标点击（不是 DOM click）
4) 若标题原生点击未跳转，则回退点击同一行的订单号区域

前提：
- Google Chrome 已登录 ERP
- 系统已给终端/宿主进程“辅助功能”权限（Accessibility）
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from typing import Any, Dict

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
TARGET_TEXT = "Giày thể thao trẻ em mùa thu mới nhất"
TARGET_INDEX = 5  # 第 5 个长标题


def osa(script: str) -> str:
    return subprocess.check_output(["osascript", "-e", script], text=True).strip()


def chrome_exec_js_by_url_prefix(url_prefix: str, js: str) -> str:
    script = f'''
    tell application "Google Chrome"
      repeat with w in windows
        repeat with t in tabs of w
          if URL of t starts with "{url_prefix}" then
            return execute t javascript {json.dumps(js)}
          end if
        end repeat
      end repeat
      return "TAB_NOT_FOUND"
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
    return chrome_exec_js_by_url_prefix(LIST_URL_PREFIX, "location.href")


def native_click(x: float, y: float) -> None:
    pt = (x, y)
    for event_type in (kCGEventMouseMoved, kCGEventLeftMouseDown, kCGEventLeftMouseUp):
        event = CGEventCreateMouseEvent(None, event_type, pt, kCGMouseButtonLeft)
        CGEventPost(kCGHIDEventTap, event)
        time.sleep(0.06)


def get_target_points() -> Dict[str, Any]:
    js = f"""
    (function() {{
      const longTitles = [...document.querySelectorAll('a.goods-title-text.pro-link')]
        .filter(a => (a.innerText || '').trim().length > 20);
      const target = longTitles[{TARGET_INDEX - 1}];
      if (!target) return JSON.stringify({{ error: 'TARGET_NOT_FOUND', count: longTitles.length }});

      target.scrollIntoView({{ block: 'center', inline: 'center' }});

      const row = target.closest('.package-virtual-table__row-wrapper');
      const orderLink = row && row.querySelector('.order-number .link');
      const chromeTop = window.outerHeight - window.innerHeight;

      function pointOf(el) {{
        if (!el) return null;
        const r = el.getBoundingClientRect();
        return {{
          x: window.screenX + r.left + r.width / 2,
          y: window.screenY + chromeTop + r.top + r.height / 2,
          rect: {{ left: r.left, top: r.top, width: r.width, height: r.height }},
          text: (el.innerText || el.textContent || '').trim()
        }};
      }}

      return JSON.stringify({{
        url: location.href,
        titleCount: longTitles.length,
        titlePoint: pointOf(target),
        orderPoint: pointOf(orderLink),
        rowText: row ? row.innerText.slice(0, 500) : ''
      }});
    }})();
    """
    raw = chrome_exec_js_by_url_prefix(LIST_URL_PREFIX, js)
    data = json.loads(raw)
    if data.get("error"):
        raise RuntimeError(f"定位目标失败: {data}")
    return data


def wait_for_navigation(before: str, timeout: float = 6.0) -> str:
    deadline = time.time() + timeout
    last = before
    while time.time() < deadline:
        time.sleep(0.4)
        try:
            last = current_url()
        except Exception:
            pass
        if last and last != before:
            return last
    return last


def main() -> int:
    chrome_focus_tab_by_url_prefix(LIST_URL_PREFIX)
    before = current_url()
    points = get_target_points()

    title_point = points.get("titlePoint")
    order_point = points.get("orderPoint")

    if not title_point:
        raise RuntimeError("未拿到标题点击坐标")

    native_click(title_point["x"], title_point["y"])
    after = wait_for_navigation(before)

    if after == before and order_point:
        native_click(order_point["x"], order_point["y"])
        after = wait_for_navigation(before)

    print(json.dumps({
        "before": before,
        "after": after,
        "navigated": after != before,
        "titlePoint": title_point,
        "orderPoint": order_point,
        "rowText": points.get("rowText", "")[:300],
    }, ensure_ascii=False, indent=2))

    return 0 if after != before else 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
