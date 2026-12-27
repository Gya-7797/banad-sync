#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 Lanlan13-14/Rules 的 banAd.yaml (payload 列表) 转成 sing-box 标准 rule-set JSON 源。

规则映射：
  - 纯 IP              -> ip_cidr: 'x.x.x.x/32'
  - '*.xxx.com' 开头通配 -> domain_suffix: 'xxx.com' (不加前导点)
  - 'xxx.com' 裸域名     -> domain_suffix: 'xxx.com'
  - 中间/内部带 '*' 的条目 -> domain_regex ( '*'->'.*', '.'->'\\.' )
"""
import json
import re
import sys


def convert(yaml_path: str, json_path: str) -> None:
    suffixes = set()
    ips = set()
    regexes = set()

    with open(yaml_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("-"):
                continue
            val = line[1:].strip().strip("'\"").strip()
            if not val:
                continue

            # 纯 IP
            if re.match(r"^[0-9]{1,3}(\.[0-9]{1,3}){3}$", val):
                ips.add(val)
                continue

            # 内部(非开头)带 * 的，转正则
            if "*" in val[1:]:
                # 去掉开头可能的前导 *，剩下的 * 作为任意字符通配
                body = val.lstrip("*")
                pat = re.escape(body).replace(r"\*", ".*")
                # 末尾若已是 .* 无需再加；确保锚定
                regexes.add(pat)
                continue

            # 开头 * 或普通域名 -> suffix（不加前导点，避免 sing-box 匹配 bug）
            s = val.lstrip("*").lstrip(".")
            suffixes.add(s)

    rules = []
    if suffixes:
        rules.append({"domain_suffix": sorted(suffixes)})
    if regexes:
        rules.append({"domain_regex": sorted(regexes)})
    if ips:
        ips_sorted = sorted(ips, key=lambda x: [int(n) for n in x.split(".")])
        rules.append({"ip_cidr": [ip + "/32" for ip in ips_sorted]})

    out = {"version": 1, "rules": rules}
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))

    print(f"domain_suffix: {len(suffixes)}")
    print(f"domain_regex: {len(regexes)}")
    print(f"ip_cidr: {len(ips)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: build.py <input.yaml> <output.json>")
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])
