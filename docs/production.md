# 新海园 · 朝晖 03

江苏省新海高级中学室外三维漫游。UHD 3840 × 2160，24 fps，60 秒。两条 MP4 在工程压缩包外，Xinhai-V3.mp4 带原创配乐及合成环境声，Xinhai-V3-Silent.mp4 为无声母版。Third.jpg 为八段中点，Review.jpg 每段包含五个时间点。

## Blender 工程
使用 Blender 3.5 打开 Xinhai-Cycles.blend。贴图已经打包。按数字键盘 0 离开相机视角，按空格浏览时间线。正 Y 向南，场景按米估计。1、181、361、541、721、901、1081、1261 帧依次切换北门、广场、新海钟楼、运动场、天文台、教学庭院、主楼、远景。工程可改机位、材质和日光，旗面采用形态键，树木和城市建筑为网格实例。音轨独立保存为 Daylight.wav。

直接在 Blender 渲染动画即可用 Cycles 对全部 1440 帧逐帧追踪光线。工程预设 40 样本上限、自适应采样、5 次反弹和降噪，较慢。输出到工程旁的 Campus_Cycles.mp4，另行添加音轨。直接渲染会与已交付视频存在差异。

## 交付视频的实际计算方式
成片采用混合流程。每个镜头第 1、91、180 帧以 Blender Cycles 在 3840 × 2160 下独立渲染，24 张原始视图见 cycles 文件夹。使用 CPU、每像素 4 个样本、最多 2 次反弹、OpenImageDenoise 和距离雾。其余 1416 帧由每帧相机矩阵和完整三维网格计算深度，按可见性在三张光追视图之间重投影采样。GPU 在这一步负责深度、可见性、旗面几何、运动模糊和输出调色。没有把参考视频或实景照片贴到场景里。所有镜头都在同一座三维校园中移动。

这项处理保留了空间视差，同时限制了单个镜头的平移范围。大幅遮挡变化、树叶、细线与金属高光附近可能有局部跳动、软化或重影。反射随已渲染的视角过渡，未在每个中间帧重新追踪光线。建筑老化是依据扫描材质生成的推定效果。校园室内、校徽、浮雕、显示屏、停车车辆、树种和周围街区不是实测复刻。以用户提供的两部航拍为主要建筑参考。项目不含参考视频和人物模型。

## 从工程包复现
常规使用仅需打开 .blend。以下步骤用于可信副本中的独立视频管线。建议 Windows、Python 3.14、支持 OpenGL 3.3 的设备、FFmpeg 和 Blender 3.5。先解压到新目录，避免重用之前的分段缓存。使用项目内提供的视图与几何缓存即可运行前两行。请只运行可信来源的脚本和二进制缓存。

    python -m pip install numpy moderngl opencv-python imageio-ffmpeg Pillow
    python motion.py

如果修改了几何或材质，请优先直接在 Blender 渲染。以下命令仅适用于原始相机路径、对象名和拓扑。photos.py 会跳过已存在的视图，重新计算需要在没有 cycles 缓存和 S00 至 S07 分段的工作副本中执行。

    blender -b Xinhai-Cycles.blend -P mesh_export.py
    blender -b Xinhai-Cycles.blend -P flag.py
    blender -b Xinhai-Cycles.blend -P photos.py
    python motion.py

如需完全从源代码生成工程，先在含 Windows 楷体 simkai.ttf 的环境执行 python model.py，再执行 blender -b -P build.py。该步骤会写入同名工程。源代码使用键入的校名生成实体文字。场景没有外部插件依赖。

## 素材
使用 Poly Haven 开放素材，包括 [Kloppenheim 06 Pure Sky](https://polyhaven.com/a/kloppenheim_06_puresky)、[Dirty Concrete](https://polyhaven.com/a/dirty_concrete)、[Concrete Wall 003](https://polyhaven.com/a/concrete_wall_003)、[Brick Wall 02](https://polyhaven.com/a/brick_wall_02)、[Pavement 04](https://polyhaven.com/a/pavement_04)、[Rough Plaster 03](https://polyhaven.com/a/rough_plaster_03)、[Grass Path 2](https://polyhaven.com/a/grass_path_2)。
