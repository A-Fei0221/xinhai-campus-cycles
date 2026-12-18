# 新海园 · 朝晖

**[进入 3D 校园漫游 ↗](https://sweetdragon0402.github.io/xinhai-campus-cycles/)**　·　[单文件离线版](https://raw.githubusercontent.com/sweetdragon0402/xinhai-campus-cycles/main/docs/index.html)

电脑用 WASD 行走，拖动视角，F 切换飞行，Q/E 升降。手机用左侧摇杆移动，拖动画面转向。底部可直达七处地标。网页版使用简化的 WebGL 2 模型，无需安装 Blender。

江苏省新海高级中学的三维校园漫游。镜头从苍梧路北门出发，穿过广场，绕过钟楼与天文台，最后升到教学区上空。

**[观看或下载 4K 成片](https://github.com/sweetdragon0402/xinhai-campus-cycles/releases/download/v3.0.0/Xinhai-V3.mp4)**　·　[无声版](https://github.com/sweetdragon0402/xinhai-campus-cycles/releases/download/v3.0.0/Xinhai-V3-Silent.mp4)　·　[Blender 工程](https://github.com/sweetdragon0402/xinhai-campus-cycles/releases/download/v3.0.0/Xinhai-Cycles.blend)　·　[完整制作包](https://github.com/sweetdragon0402/xinhai-campus-cycles/releases/download/v3.0.0/Xinhai-V3-Project.zip)

![八个镜头的中点画面](preview/Third.jpg)

## 场景与影片

| 项目 | 规格 |
|---|---|
| 画面 | 3840 × 2160 · 24 fps · 60 秒 |
| 工程 | Blender 3.5 · Cycles · 八台动画摄影机 |
| 场景 | 室外建筑、树木实例、旗面动画和城市远景 |
| 声音 | 原创合成配乐与环境声 |

依据两段校园航拍和公开照片估建。建筑尺度、浮雕、植被与周边街区有艺术化处理。个人作品，与学校官方发布无关。

成片采用混合渲染。每段从起点、中点和终点取三张 Cycles 原生 4K 视图，其余帧利用每帧相机和三维网格进行深度重投影。局部遮挡和高光变化可能有偏差。工程中也保留了全部 1440 帧逐帧光线追踪的设置。

## 使用

- **自由查看场景**　打开 Release 中的 `Xinhai-Cycles.blend`，按小键盘 0 退出相机视角。七张纹理及环境图已内嵌。
- **复现视频**　下载 [v3.0.0 完整制作包](https://github.com/sweetdragon0402/xinhai-campus-cycles/releases/tag/v3.0.0)，解压到独立目录。包内含脚本、光追视图、几何缓存和音轨。仓库源码不含大型资源。
- **检查细节**　参阅 [40 帧分镜图](preview/Review.jpg)、[渲染步骤与素材出处](docs/production.md) 和 [SHA-256 校验值](SHA256SUMS)。

项目使用 [Poly Haven](https://polyhaven.com/) 的开放素材。参考航拍原片未随项目发布。

