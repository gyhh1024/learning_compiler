# Lab 7: Stack Virtual Machine (栈式虚拟机)

## 学习目标

- 理解虚拟机的基本结构：取指-译码-执行循环
- 掌握栈式虚拟机的运行原理
- 理解函数调用栈和返回地址的管理
- 理解编译器后端如何将 IR 指令"运行"起来

## 背景知识

### 虚拟机是什么？

虚拟机 (VM) 是一个软件模拟的"计算机"。它不执行 x86 或 ARM 指令，而是执行我们自己定义的 IR 指令：

```
        真实 CPU                我们的 VM
        ────────               ─────────
        执行 x86 指令          执行 IR 指令 (Push, Add, Jmp, Call...)
        有物理寄存器           有 Python 变量 (ip, stack, variables)
        有硬件栈              有 Python list (call_stack)
        有内存                有 Python dict (variables)
```

### 取指-译码-执行循环

这是所有 CPU 和虚拟机的基础：

```python
while ip < len(instructions):
    inst = instructions[ip]   # 1. 取指 (fetch)
    execute(inst)              # 2. 译码+执行 (decode + execute)
    ip += 1                    # 3. 前进到下一条指令
```

### 栈式虚拟机的操作数

栈式 VM 不显式指定操作数——操作数隐含在栈上：

```
Push 5      栈: [5]
Push 3      栈: [5, 3]
Add         栈: [8]        ← 弹出 5 和 3，压入 8
```

与寄存器式 VM 对比：`ADD r1, r2, r3` (显式指定寄存器)  vs  `Add` (隐式在栈上)

### 函数调用机制

```
CALL func:
  1. 将当前 ip (返回地址) 压入 call_stack
  2. 跳转到 Label func

RET:
  1. 从 call_stack 弹出返回地址
  2. 跳转到返回地址
```

## 你需要完成的部分

打开 `src/vm.py`，完成三个方法：

### 1. `__init__(instructions)` — 初始化 VM 状态

设置：
- `self.instructions` = 指令列表
- `self.ip` = 0（指令指针）
- `self.stack` = []（操作数栈）
- `self.variables` = {}（变量存储）
- `self.call_stack` = []（调用栈）

### 2. `run()` — 主循环

`while self.ip < len(self.instructions):` 循环执行每条指令。

### 3. `_execute(inst)` — 执行单条指令

这是最大的方法——根据指令类型执行对应操作。

**关键细节：**
- 算术指令：**先 pop b，再 pop a**（因为 b 是后入栈的）
- 比较指令结果用 1/0 表示 true/false
- `Jmp`/`Jmpf`/`Call`/`Ret` 会直接修改 `self.ip`——不要 `ip += 1`
- 其他指令执行后要 `self.ip += 1`
- `Label` 是空操作（no-op）

## 提示

- 除法用 `//`（整数除法），不是 `/`
- `Not`：Python 的 `not a` 对整数：`not 1` → `False`, `not 0` → `True`
  所以 `push(not a)` 需要特殊处理：`self._push(0 if a else 1)`
  或者用 `self._push(int(not a))`
- Label 指令虽然不执行任何操作，但 ip 仍然需要 +1
- 用 `isinstance()` 检查指令类型
- `self._find_label(name)` 已提供，返回标签在指令列表中的索引

## 验证

```bash
cd tiny-compiler
python -m pytest tests/test_vm.py -v
```

如果所有 20+ 个测试全部通过，恭喜——你已经完成了一个完整的编译器！

最终测试：用编译器运行示例程序：

```bash
cd tiny-compiler
python src/compiler.py examples/fibonacci.mini
# 输出: 55

python src/compiler.py examples/factorial.mini
# 输出: 120

python src/compiler.py examples/sum_loop.mini
# 输出: 45
```

## 思考题

1. 栈式 VM 和寄存器式 VM 各有什么优缺点？为什么 JVM 选择了栈式？
2. 如果想让 VM 支持调试功能（如单步执行、查看栈内容），需要加什么？
3. 当前 VM 没有对函数调用的栈帧做隔离——`fn foo() { x: int = 1; }` 和 `fn bar() { x: int = 2; }` 中的 `x` 会互相覆盖吗？为什么会/不会？（提示：想想 `Store` 的 key）
