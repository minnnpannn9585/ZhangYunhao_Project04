# 3D 第三人称键位解谜项目说明

当前玩法和以后的修改记录以项目根目录的 `项目介绍与修改日志.md` 为准。
这份文档保留 3D 改造时的结构说明，其中的按键操作已经过时。

这份文档解释本次改造做了什么、现在的程序如何运行，以及你以后怎样修改它。
项目使用 Unity `2022.3.62f1` 和 URP。

## 1. 运行方法

1. 用 Unity Hub 打开项目。
2. 打开 `Assets/Game/Scenes/PlatformerDemo.unity`。
3. 点击 Play。

基本操作：

- `W/A/S/D`：前后左右移动。
- 鼠标：旋转第三人称相机。
- `Space`：跳跃。
- `F`：与告示牌或拉杆交互；对话打开后继续按 `F` 翻页。
- `Tab`：打开键位分配界面。
- 方向键：在键盘界面移动光标。
- `Enter`：确认。
- `Escape`：返回上一层，最后关闭键位界面。

## 2. 演示关卡的完整流程

玩家出生在通道起点。

1. 靠近棕色告示牌并按 `F`，阅读三行说明。
2. 继续前进，进入红色区域。
3. 红色区域会封锁物理按键 `W`，因此 `MoveForward` 动作暂时失效。
4. 按 `Tab` 打开键位界面，再按 `Enter` 进入键盘网格。
5. 用方向键移动到变成封锁状态的 `W`，按 `Enter` 选中它。
6. 移动到一个没有被封锁的空闲键，例如 `E`，再按 `Enter`。
7. `MoveForward` 现在由 `E` 控制。按两次 `Escape` 关闭菜单。
8. 使用新按键前进，靠近黄色拉杆并按 `F`。
9. 蓝色门向上打开，玩家可以进入出口平台。

被封锁的源键可以被选中，这是谜题能够成立的关键；被封锁的目标键不能接收动作。

## 3. 这次改造的主要结果

原项目使用 `Rigidbody2D`、`Collider2D` 和正交相机。现在已经改为：

- Starter Assets 的 3D 人形模型和动画。
- Unity `CharacterController`。
- 透视第三人称相机。
- XZ 平面四向移动和 Y 轴跳跃。
- `Physics.CheckSphere` 地面检测。
- `Physics.OverlapSphere` 范围交互。
- 3D `Collider` 和 3D Trigger。
- 标准 URP Forward Renderer。

以下玩法被保留：

- 键位重映射。
- 临时封锁物理按键。
- 模态输入锁。
- 键盘网格 UI。
- 对话。
- 交互接口。
- 拉杆和门。

### 当前文件夹结构

```text
Assets/
├─ Game/                 本项目自己编写和创建的内容
│  ├─ Scenes/            唯一的 3D 主场景
│  ├─ Scripts/           键位、角色、UI、对话和交互代码
│  ├─ Data/              对话等数据资产
│  └─ Materials/         关卡使用的简单材质
├─ Config/Rendering/     URP 3D 渲染配置
├─ StarterAssets/        角色模型、动画、声音和精简控制器
└─ TextMesh Pro/         UI 文字运行资源
```

旧 2D 场景模板、Starter Assets Playground、移动端输入、教程、环境示例和未使用
Unity 包已经删除。

## 4. 为什么没有直接保留 Starter Assets 原版输入

下载包的原版控制器依赖 Input System 和 Cinemachine，而且包含设备切换、手柄、
模拟输入、冲刺、刚体推动等功能。原项目的谜题则以 `KeyCode` 和旧版 Input Manager
为核心。如果同时保留两套输入，重映射和按键封锁只会影响其中一套，程序会变得难懂。

因此本项目采用以下方式：

1. 保留下载包的角色模型、骨骼、动画、Animator Controller、材质和声音。
2. 保留 `CharacterController` 的运动方式。
3. 精简 `ThirdPersonController.cs`，让它直接读取 `KeyBindingManager`。
4. 使用一个很短的 `ThirdPersonCamera.cs` 替代 Cinemachine。
5. 不安装 Input System，不保留 `PlayerInput` 和 `StarterAssetsInputs`。

这样只有一条输入路径，封锁和重映射一定会影响角色。

## 5. 总体数据流

正常移动时：

```text
键盘
  ↓
KeyBindingManager
  ↓ 检查“动作绑定到哪个键”以及“该键是否被封锁”
ThirdPersonController
  ↓
CharacterController.Move
  ↓
Animator 参数
```

交互时：

```text
F 对应的 Interact 动作
  ↓
ThirdPersonController
  ↓
PlayerInteractor.InteractWithNearest
  ↓
最近的 IInteractable
  ├─ DialogueTrigger → DialogueUIController
  └─ Lever → Door.Toggle
```

UI 打开时：

```text
对话或键位菜单
  ↓
GameplayInputGate.Push
  ↓
角色移动和相机旋转暂停
  ↓
UI 关闭时 GameplayInputGate.Pop
```

## 6. 场景结构

主场景是 `Assets/Game/Scenes/PlatformerDemo.unity`。

- `Player`
  - Starter Assets 人形、骨骼和 Animator。
  - `CharacterController`：实体碰撞。
  - `ThirdPersonController`：移动、跳跃、重力、动画和输入。
  - `PlayerInteractor`：寻找附近交互物。
- `Main Camera`
  - 普通透视 Camera。
  - `ThirdPersonCamera`：围绕玩家旋转和跟随。
- `Systems`
  - `KeyBindingManager`
  - `DialogueUIController`
  - `KeyboardGridUI`
  - `KeyRemapMenuController`
- `Canvas`
  - 顶部操作提示。
  - 对话 UI 和键位 UI 会在运行时创建到这里。
- `EventSystem`
  - Unity UI 事件系统。
- `Instruction Sign`
  - Trigger Collider。
  - `DialogueTrigger`。
- `W Key Block Zone`
  - 红色 Trigger。
  - `KeyboardKeyBlocker`，配置为封锁 `W`。
- `Lever`
  - `Lever`，引用场景中的 `Door`。
- `Door`
  - `Door`，打开时向上移动。
- `Ground`、两侧墙和 `Exit Platform`
  - 普通 3D MeshRenderer 与 Collider。

Build Settings 中只启用了这个主场景。

## 7. 核心脚本逐个解释

### `GameAction.cs`

它只保存“游戏动作”的名字：

- `MoveForward`
- `MoveBackward`
- `MoveLeft`
- `MoveRight`
- `Jump`
- `Interact`

动作不是物理键。`MoveForward` 默认由 `W` 执行，但运行时可以换到 `E`。

### `KeyBindingManager.cs`

这是键位谜题的唯一数据中心。

它保存两组对应关系：

- `actionToKey`：从动作查按键。
- `keyToAction`：从按键查动作。

它还保存 `blockedKeys`，表示当前不能使用的物理键。

角色不能直接调用 `Input.GetKey(KeyCode.W)`，而应该调用：

```csharp
bindings.IsActionPressed(GameAction.MoveForward)
```

这个方法会先找到当前绑定，再检查按键有没有被封锁，最后才读取输入。

`TryRebind` 的规则：

- 源键必须绑定了动作。
- 源键即使被封锁也可以选中。
- 目标键不能被封锁。
- 目标键为空时，动作直接移动过去。
- 目标键已有动作时，两个动作交换。

### `KeyboardKeyBlocker.cs`

这是一个 3D Trigger 组件。

玩家进入时，它把 Inspector 中配置的键加入 `blockedKeys`；玩家离开时再移除。
它封锁的是物理键，不是动作。因此如果 `W` 被封锁，但 `MoveForward` 已经换到 `E`，
玩家仍然可以前进。

### `ThirdPersonController.cs`

路径：
`Assets/StarterAssets/ThirdPersonController/Scripts/ThirdPersonController.cs`

每帧依次执行：

1. 用 `Physics.CheckSphere` 检查脚下是否有地面。
2. 从 `KeyBindingManager` 读取四个移动动作。
3. 如果按下跳跃且角色着地，计算向上的初速度。
4. 如果按下交互，调用 `PlayerInteractor`。
5. 把输入转换成相对于相机的世界方向。
6. 用 `CharacterController.Move` 同时执行水平移动和垂直移动。
7. 持续累加重力。
8. 更新 Animator 的 `Speed`、`Grounded`、`Jump`、`FreeFall` 和
   `MotionSpeed` 参数。

跳跃速度使用：

```text
sqrt(跳跃高度 × -2 × 重力)
```

这是基础运动学公式，可以保证 `JumpHeight` 大致对应角色能跳到的高度。

### `ThirdPersonCamera.cs`

这个脚本只做三件事：

1. 读取鼠标 X/Y。
2. 计算围绕玩家的 yaw 和 pitch。
3. 把相机放在玩家后方固定距离。

对话或键位菜单打开后，它不再读取鼠标，并释放鼠标光标。

主要参数：

- `Distance`：相机离玩家的距离。
- `Height`：相机观察中心的高度。
- `Mouse Sensitivity`：鼠标灵敏度。
- `Minimum/Maximum Pitch`：上下观察角度限制。

### `PlayerInteractor.cs`

按交互键时，它调用 `Physics.OverlapSphere` 查找玩家周围的 Collider。
然后比较距离，只对最近的 `IInteractable` 调用 `Interact`。

这样不需要在玩家身上再放一个大 Trigger，也不需要维护“进入列表”和“离开列表”。

`Interaction Radius` 决定最远交互距离。选中玩家时，Scene 视图会显示黄色范围球。

### `IInteractable.cs`

这是一个接口。任何对象只要实现：

```csharp
void Interact(GameObject interactor)
```

就能被玩家交互。`Lever` 和 `DialogueTrigger` 都实现了它。

### `Lever.cs` 与 `Door.cs`

`Lever` 只保存一个 `Door` 引用。交互时调用 `Door.Toggle()`。

`Door` 记录自己最初的关闭位置：

- 关闭：回到初始位置。
- 打开：移动到初始位置上方 `openHeight` 米。

这里故意没有使用 Animator、协程或复杂状态机，便于理解。

### `DialogueData.cs`

它是 ScriptableObject 数据，只保存：

- 说话人名字。
- 多行文本。

场景使用的数据在 `Assets/Game/Data/Platformer/SampleDialogue.asset`。

### `DialogueTrigger.cs`

玩家与告示牌交互时，它把对应 `DialogueData` 交给
`DialogueUIController.Advance`。

### `DialogueUIController.cs`

它在运行时创建简单的对话面板。第一次 `F` 打开第一行，之后每次 `F` 显示下一行，
最后一次关闭。

对话打开时会调用 `GameplayInputGate.Push()`，因此角色不会一边读对话一边走。
由于角色控制器此时已经被锁，对话脚本自己读取当前的 `Interact` 动作来翻页。

### `GameplayInputGate.cs`

它是一个计数器，而不是单一 `bool`。

- 打开一个模态 UI：`Push()`。
- 关闭一个模态 UI：`Pop()`。
- 计数大于零：`IsLocked == true`。

使用计数可以避免两个 UI 同时打开时，一个 UI 关闭就错误地恢复角色输入。

### 键位 UI 三个脚本

- `KeyboardLayoutSO.cs`：描述 QWERTY 键盘每行有哪些键。
- `KeyboardGridUI.cs`：创建按键格子、显示绑定和封锁状态、移动光标。
- `KeyButtonView.cs`：负责一个格子的文字和颜色。
- `KeyRemapMenuController.cs`：控制菜单状态和确认/取消逻辑。

菜单导航固定使用方向键、Enter 和 Escape，不参与重映射。这样玩家不可能把菜单操作
也改坏，导致无法退出。

## 8. Starter Assets 中实际保留的内容

只保留：

- 人形 FBX。
- 动画 FBX。
- Animator Controller。
- 三个角色材质及纹理。
- 脚步和落地声音。
- `PlayerArmature.prefab`。
- 精简后的 `ThirdPersonController.cs`。
- Starter Assets 许可证。
- Starter Assets 的 URP Forward Renderer 配置。

没有导入：

- Mobile 控制器。
- TutorialInfo。
- Playground 示例场景。
- 大套环境模型。
- Input Actions。
- Input System 输入脚本。
- Cinemachine 相机 Prefab。
- 刚体推动脚本。

## 9. 删除的旧内容

- `PlayerMotor2D.cs`：2D 刚体移动已不再使用。
- 原 `PlayerController.cs`：它只适用于旧 2D Motor，输入工作现在由精简的
  `ThirdPersonController` 完成。
- 旧的 2D Scene Template。
- 旧 URP 2D Renderer 配置。
- TextMesh Pro 的 Examples & Extras；运行时 TMP 字体和资源仍然保留。
- Starter Assets 中与本项目无关的教程、移动端和示例内容。

`Platformer` 命名空间被保留，是为了避免无意义的大量重命名。它现在表示项目原有的
玩法模块，不代表程序仍然使用 2D。

## 10. 常用修改方法

### 修改角色速度或跳跃

选中场景中的 `Player`，在 `Third Person Controller` 中调整：

- `Move Speed`
- `Rotation Speed`
- `Jump Height`
- `Gravity`

### 修改相机

选中 `Main Camera`，在 `Third Person Camera` 中调整距离、高度和灵敏度。

### 修改交互距离

选中 `Player`，调整 `Player Interactor > Interaction Radius`。

### 修改被封锁的键

选中 `W Key Block Zone`，修改 `Keyboard Key Blocker > Keys To Block`。

### 添加新的交互对象

1. 创建一个脚本并实现 `IInteractable`。
2. 把脚本和 3D Collider 放到场景对象上。
3. 确保对象在玩家的交互半径内。

不需要修改玩家代码。

### 添加新的可重映射动作

1. 在 `GameAction` 中增加枚举值。
2. 在 `KeyBindingManager.defaultBindings` 增加默认键。
3. 在真正执行该功能的脚本中调用 `IsActionPressed` 或 `IsActionDown`。

## 11. 验证结果

本次改造使用 Unity `2022.3.62f1` 执行了批处理编译和场景检查。

检查内容：

- C# 编译成功。
- 主场景可以由 Unity 正常加载。
- 场景没有 Missing Script。
- Player 包含 `CharacterController`、`ThirdPersonController` 和
  `PlayerInteractor`。
- Main Camera 包含相机跟随脚本。
- Systems 包含键位、对话和键位 UI 管理器。
- 告示牌、封锁区、拉杆和门都存在。
- URP 3D Render Pipeline 已分配。
- Build Settings 只启用了 `PlatformerDemo.unity`。

Unity 日志中的 Package Manager 或 Burst 初始化信息属于编辑器正常启动信息，不是本项目
脚本错误。

## 12. 常见问题

### 进入红区后 W 失效

这是设计目标。按 `Tab` 重分配 `MoveForward`。

### 重分配后仍按 W

动作已经搬到新键。键位面板格子中显示的动作名称就是当前结果。

### 角色不能移动

检查：

1. 是否仍有对话或键位菜单打开。
2. `Systems` 是否存在 `KeyBindingManager`。
3. Player 是否仍然带有 `ThirdPersonController` 和 `CharacterController`。

### 角色穿过地面

检查地面是否有 3D Collider，并确认 `Ground Layers` 包含地面所在 Layer。

### F 没有反应

确认交互对象有 Collider，并在 `Interaction Radius` 内。按 Scene 视图中的黄色球判断距离。

### 中文出现方框

默认 TMP 字体不一定包含中文字形。程序逻辑不受影响。正式项目可以导入包含中文的字体，
创建 TMP Font Asset，再设置为 TMP 默认字体或赋给对话文本。
