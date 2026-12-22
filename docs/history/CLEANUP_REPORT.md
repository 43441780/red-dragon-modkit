# 数据整理与 D 盘深度清理报告

日期：2026-12-04

## 1. 结果

```text
D 盘清理前：已用 94.6 GB，剩余 18.6 GB
D 盘清理后：已用 39.4 GB，剩余 73.7 GB
释放：约 55 GB
```

```text
C 盘：本次未做深度清理
```

游戏文件：

```text
newpath_install.py status -> pristine: True
install_build.py --status -> ZZ_1.dat / NDF_Win.dat[0] / NDF_Win.dat[1] pristine
```

## 2. 项目拆分

### 活跃方向

```text
数据读取
  dat / NDF / SPK / VBUF / IBUF / LZ+ / skeleton pack

模型导入导出
  OBJ <-> SPK VBUF
  新路径 / skeleton block / dat 安装恢复
```

活跃代码：

```text
tools/ 约 0.87 GB（其中包含解压后的 Blender 工具）
docs/  活跃文档
exported/model3d/ 模型源文件
```

### 已搁置

移动到 `shelved/`：

```text
shelved/projects/editor/      编辑器 / 网页 UI
shelved/projects/bigmek/      Big Mek 网页端 / 规则书
shelved/projects/             其他旧项目
shelved/tools_legacy/         旧实验工具（570+ 文件）
shelved/docs/                 旧文档/计划/日志
shelved/reverse_engineering/  asm/re/obj 逆向产物
shelved/bigmek_data/          Big Mek 部件/schema 源数据
shelved/cleanup_log.txt       本次操作日志
```

`shelved/` 大小约 0.44 GB，只作历史资料，不保证可运行。

## 3. 删除的生成物

```text
exported/bigmek/packages*        旧包缓存
exported/bigmek/packages_compose
exported/bigmek/parts_auto
exported/bigmek/variant_*        clone/装配实验
exported/*.dat                  测试构建
exported/*.spk                  测试 mesh（保留 _base/_skeleton）
exported/model3d/*.dat/*.spk    模型测试构建
exported/_newpath_build/        新路径构建缓存
exported/_e2e/                  端到端测试缓存
exported/launch/                截图
exported/crashreports/
extract/                        游戏资源提取缓存
tools/_vendor3d/*.zip           重复 Blender 压缩包
```

## 4. 保留的数据

```text
exported/*.orig                 游戏原文件备份
exported/_base_mesh.spk         模型注入基础 mesh pack
exported/_skeleton_all.spk      skeleton 导出
exported/_skeleton_us.spk       skeleton 导出
exported/model3d/               自建模型 + T-34 源资产
exported/release_v2/            v2 发布清单/说明
exported/BigMek_ModelToolchain_v2.0.0.zip 及 .sha256
tools/_vendor3d/                解压后的 Blender 工具
```

## 5. 活跃入口

```text
README.md              项目说明
PROJECT_STATUS.md      当前状态
SHELVED_PROJECTS.md    搁置项目清单
CHANGELOG.md           更新日志
tools/README.md        活跃工具索引
docs/README.md         活跃文档索引
```

## 6. 注意事项

- `shelved/` 中的工具依赖旧路径，恢复运行需要自行改路径/补依赖；
- 当前 `tools/` 还有约 0.87 GB，主要是 `_vendor3d` 的 Blender；
  如果只做纯解析/导出、不做 Blender 编辑，可以再删除它；
- 游戏当前处于 pristine 状态，没有残留修改。
