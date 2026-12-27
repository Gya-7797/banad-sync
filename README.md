# banAd.srs

自动同步自 [Lanlan13-14/Rules](https://github.com/Lanlan13-14/Rules) 的广告拦截规则，编译为 sing-box / Karing 可直接使用的 `.srs` 格式。

## 使用（Karing）

1. 打开 Karing → 设置 → 分流 → 分流规则 → 编辑 → 自定义分流组
2. 新增一条规则，类型选 **Rule Set**
3. 填入下载地址（raw 链接）：

```
https://raw.githubusercontent.com/<你的用户名>/<仓库名>/main/banAd.srs
```

4. 匹配动作选 **拦截**

## 自动更新

GitHub Actions 每天 UTC 00:00 自动从原仓库拉取最新 `banAd.yaml` 并重新编译，有更新时自动提交。

## 手动触发

在仓库 Actions 页面的 "Sync banAd.srs" 工作流里点 Run workflow。
