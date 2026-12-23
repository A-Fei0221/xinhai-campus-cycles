# 新海园的 Three.js 工程

[进入校园](https://a-fei0221.github.io/xinhai-campus-cycles/)　·　[模型图册](https://a-fei0221.github.io/xinhai-campus-cycles/details.html)　·　[教室](https://a-fei0221.github.io/xinhai-campus-cycles/#rooms)　·　[下载 GLB](https://a-fei0221.github.io/xinhai-campus-cycles/model.html)　·　[下课路线](https://a-fei0221.github.io/xinhai-campus-cycles/#walk)

## 运行与离线打包

直接打开仓库的 `docs/index.html` 即可运行，请保留同目录的脚本和音乐。旧版七个地标的网页在 `docs/lite.html`。网页使用 WebGL 2，推荐使用开启硬件加速的新版浏览器。

从本目录运行以下命令。Node.js 20 以上可用，第一步只用 Node 标准库。解包会覆盖本地生成的模型和相应贴图，修改前请自行保留工作副本。

```sh
node web/restore.mjs
npm ci
npm test
npm run camera
npm run build
```

- `build/test.html` 是带两首配乐的独立离线版，`build/xinhai.glb` 是带贴图的标准 glTF 2.0 场景，能导入 Blender。动态人物与运镜逻辑由脚本驱动。
- `web/restore.mjs` 读取 `../docs/campus.json`，校验分块和完整模型的 SHA-256，再解出模型、全景天空、纹理、缩略图和音乐。网页和源码共用一份模型数据。
- `npm run pages` 将静态站点写到 `build/site`。发布时将生成文件复制到 `../docs/`，保留该目录中的轻量版、制作笔记和 `.nojekyll`。
- `npm run preview` 检查离线版、手机布局、120 间教室的贴图和 360 个站位。`node test/download.cjs ../docs/model.html` 检查模型下载与本地文件是否一致。默认使用 macOS 上的 Edge，其他环境可用 `EDGE_PATH` 指定 Chromium。

### 模型细节与图册

直接打开仓库的 `docs/details.html`，可以先看按主题分类的渲染图。点击「进入三维视图」会打开对应的模型位置。漫游中的「目录 → 模型细节」与这份图册共用同一组数据。按 I 选择细节、左右键切换、R 复位、Esc 返回。

- `web/studies.mjs` 记录 76 处视点、目标、光照和展示时间。新增 `#view-stand`、`#view-field-entry`、`#view-pavilion-roof`、`#view-pavilion-bell`。运行 `node test/entrance.mjs` 可检查导出模型中主席台北侧通道的净空。用 `#view-uniform` 看校服，`#view-inscription` 看铭牌，`#view-evening` 看天井夜景。
- `web/showcase.mjs` 临时排列四名人物以便对照衣领、肩袖和裤缝。切回漫游时还原实例，模型与影片时间轴保持不变。
- `npm run pages` 会沿用同版本模型已发布的图册。修改模型后，在本目录依次运行以下命令即可重新渲染。需要支持 WebGL 2 的 Chromium 与 FFmpeg（含 libwebp）。

```sh
npm run build
npm run pages
node test/studies.mjs --refresh
node web/album.mjs
node web/album.mjs --standalone
npm run check:album
```

静态站点使用 `build/site/details.html` 和 `build/site/album/`。单文件预览为 `build/新海高中·模型图册.html`，内嵌全部预览图。离线三维链接、原图和模型下载分别使用同目录下的 `test.html`、`views/` 和 `xinhai.glb`。已有渲染缓存时运行 `npm run album` 可跳过重复渲染。

### 年级与课堂

`src/topics.py` 存放 120 组原创练习，`src/lessonart.py` 生成课件、两侧黑板及后墙板报，`src/lessons.py` 将各自的贴图装入模型。浏览器以低分辨率图集展示远处教室，近处保留至多六间教室的高清贴图。打开 `#rooms` 可按年级和楼层选择。

每栋模型有四层，每层南北各五间。编号从 0 开始，依次为凌云、修远、登高，每层按北 A 至 E、南 A 至 E 排列。`#room-13` 直接进入高一二层北侧 D。标记仅对应模型位置，课题和座次均非学校真实课表。

## 重新生成

几何脚本使用 Python 3.13、Fontconfig、中文字体，音频及影片使用 FFmpeg。先完成上面的解包，再在 Python 虚拟环境中运行以下命令。

```sh
python -m pip install -r requirements.txt
AO=96 python src/run.py
npm run camera
node test/thumbnails.cjs
python src/score.py
python src/score.py --walk
npm run build
npm test
python test/proximity.py
python test/proximity.py build/bell.json
```

`XH_FONT_BRUSH`、`XH_FONT_KAI`、`XH_FONT_BOLD`、`XH_FONT_LATIN` 可分别指向字体文件。校门笔画已保存在 `assets/campus-letters.json` 中，无需原照片。运镜路径在 `web/timeline.mjs` 和 `web/bell.mjs` 中。修改学校的建筑位置时也要检查 `web/lessonwalk.mjs` 的步行范围。

```sh
node test/film.cjs --width=3840 --fps=30 --samples=3 --crf=16
node test/film.cjs --walk --width=1920 --fps=30 --out=build/after-bell.mp4
blender -b -t 8 --python src/blender.py -- --audit
```

只需执行前面的解包和 `npm run camera`，就能用上述 Blender 命令生成 `build/xinhai.blend`。两个场景共享可编辑建筑和人物，有独立的时间轴及配乐。

工程使用三张 [Poly Haven](https://polyhaven.com/hdris) CC0 天空。默认从已打包的网页天空解码上半球，地平线以下用渐变补齐。若需要完整动态范围，可把下列原始 HDR 文件按链接名称加 `.hdr` 后缀放入 `refs/` 再生成。

- [kloofendal_48d_partly_cloudy_puresky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky)
- [kloppenheim_06_puresky](https://polyhaven.com/a/kloppenheim_06_puresky)
- [qwantani_dusk_1_puresky](https://polyhaven.com/a/qwantani_dusk_1_puresky)

## 建模依据

- [新海 TV 校园航拍](https://www.douyin.com/video/7635209298373874545) 与 [高三加油](https://www.douyin.com/video/7646438903049783929) 用于比对南门、图书馆、教学区和主楼。
- [白月光乱cut 远足](https://www.douyin.com/video/7628253130928524553)、[抢饭日常](https://www.douyin.com/video/7572929086302925243)、[晚自习](https://www.douyin.com/video/7706599559720235641) 用于比对北门、走廊、门厅及桥下空间。
- [《熠熠生辉》](https://www.douyin.com/video/7693390365818178859) 中的课桌椅与走廊，以及 [2026 年校园照片](https://www.douyin.com/note/7689087206556503781) 中的铜金盾徽，用于估计家具和材质。
- [校园旧景](https://blog.sina.com.cn/s/blog_62901c890102wkxm.html) 与 [江苏科技大学实景图](https://ssc.just.edu.cn/2025/0215/c6466a357428/page.htm) 补充石刻、园林与楼内细节。
- “同道鼎新”大字参照照片重画，铭牌捐赠小字重新排版。门厅竖幅采用校内标语，文轩亭保留怡园北端原址，按正面和隔水照片调整手写匾额、柱础、悬钟和亭后环境。楹联小款、操场入口宽度及校服色值为估计。
- 学校名称、校徽与题字用作场景识别，相关标识权益归原权利人。人物、板书和陈设为示意，建筑、路径与颜色根据可见画面估算。此项目仅供欣赏，不能用作实地导航或测绘。项目未打包参考视频、现场照片或个人信息。
