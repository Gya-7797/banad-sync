#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 Lanlan13-14/Rules 的 banAd.yaml (payload 列表) 转成 sing-box 标准 rule-set JSON 源。

规则映射：
  - '*.xxx.com'  -> domain_suffix: '.xxx.com'
  - 'xxx.com'    -> domain_suffix: '.xxx.com'
  - 纯 IP        -> ip_cidr: 'x.x.x.x/32'
"""
import json
import re
import sys


def convert(yaml_path: str, json_path: str) -> None:
    suffixes = set()
    ips = set()
    with open(yaml_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("-"):
                continue
            # 去掉 '- ' 前缀，再去掉首尾引号
            val = line[1:].strip().strip("'\"").strip()
            if not val:
                continue
            s = val.lstrip("*")
            if re.match(r"^[0-9]{1,3}(\.[0-9]{1,3}){3}$", s):
                ips.add(s)
            else:
                suffixes.add("." + s if not s.startswith(".") else s)

    rules = []
    if suffixes:
        rules.append({"domain_suffix": sorted(suffixes)})
    if ips:
        ips_sorted = sorted(ips, key=lambda x: [int(n) for n in x.split(".")])
        rules.append({"ip_cidr": [ip + "/32" for ip in ips_sorted]})

    out = {"version": 1, "rules": rules}
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

    print(f"domain_suffix: {len(suffixes)}")
    print(f"ip_cidr: {len(ips)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: build.py <input.yaml> <output.json>")
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])
