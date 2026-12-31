# WeiLin-Comfyui-Tools 云数据库（Danbooru 中文标签）

本仓库供 [WeiLin-Comfyui-Tools](https://github.com/weilin9999/WeiLin-Comfyui-Tools) 的“共享云仓库”使用，Danbooru 中文数据来自 [amenorira/danbooru-tags-data-zh](https://github.com/amenorira/danbooru-tags-data-zh)（2026-12-26 版本，共 100,771 条标签）。

## 目录结构

- `tags/2025_03_31/tags_2025_03_31.sql`：沿用原云仓库的 Tag 分类数据（4,086 条）。
- `danbooru/2026_12_26/danbooru_2026_12_26_001.sql`：由 `danbooru-tags-data-zh` 生成的完整 Danbooru 标签库（100,771 条）。
- `tools/build_danbooru_sql.py`：从 CSV 重新生成 Danbooru SQL 的脚本。

## 字段映射

| danbooru_tag 字段 | 来源 | 说明 |
| --- | --- | --- |
| `id_index` | 生成 | 按 `count` 降序编号，安装时覆盖旧记录 |
| `tag` | `tag` | 标签原名 |
| `color_id` | `category` | 0 通用 / 1 画师 / 3 作品 / 4 角色 / 5 元标签 |
| `translate` | `zh` | 简体中文译名 |
| `hot` | `count` | 图片数量 |
| `aliases` | `aliases` | `|` 分隔的别名文本 |

## 更新数据

```bash
git clone --depth 1 https://github.com/amenorira/danbooru-tags-data-zh.git /tmp/danbooru-tags-data-zh
python tools/build_danbooru_sql.py \
  --csv-dir /tmp/danbooru-tags-data-zh/tags \
  --date 2026_12_26
```

日期目录名使用数据版本日期，插件会自动读取 `danbooru` 下最新的日期目录。

## 发布到 GitHub

```bash
cd user/weilin-prompt-cloud
git init -b main
git add .
git commit -m "Add updated danbooru tags cloud database"
git remote add origin https://github.com/<你的用户名>/<仓库名>.git
git push -u origin main
```

然后在 `custom_nodes/WeiLin-Comfyui-Tools/init.json` 中设置：

```json
{
  "cloud_repo": "<你的用户名>/<仓库名>",
  "cloud_branch": "main"
}
```

## 在插件中使用

打开插件 UI 的“共享云仓库”→“Danbooru 数据库”，进入 `2026_12_26` 目录点击安装即可。安装 SQL 会按 `id_index` 替换旧数据，并将已安装记录写入 `user_cloud_package.json`。空数据库首次启动时，插件会自动读取云仓库 `danbooru` 下最新的日期目录并安装其中的 SQL 文件。

## 许可

Danbooru 中文数据来自 `amenorira/danbooru-tags-data-zh`，遵循其 MITNC-1.0 许可，详见 `LICENSE`。
