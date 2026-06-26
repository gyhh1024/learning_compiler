# Lab 6: IR Generation (中间代码生成)

## 学习目标

- 理解 AST（树形结构）到 IR（线性指令序列）的转换
- 掌握基于栈的代码生成模式
- 理解标签 (label) 和条件跳转如何实现控制流
- 理解函数调用的调用约定 (calling convention)

## 背景知识

### 为什么需要 IR？

AST 是树形的（嵌套结构），但 CPU 执行的是线性指令序列。IR（中间表示）是两者之间的桥梁：

```
AST:                          IR:
    +                        Push 1
   / \                       Push 2
  1   *                      Push 3
     / \                     Mul
    2   3                    Add
                             Print
```

对于 `print 1 + 2 * 3;`，先算 `2 * 3`，再加 `1`。IR 指令按"后缀序"排列——操作数在操作符之前入栈。

### 表达式的代码生成

树的**后序遍历**天然产生正确的栈式指令：

```python
def gen_expr(node):
    if node is IntegerLiteral:
        emit Push(node.value)
    elif node is BinaryExpr:
        gen_expr(node.left)    # 左操作数入栈
        gen_expr(node.right)   # 右操作数入栈
        emit OpFor(node.op)    # 弹出两个，运算，结果压栈
```

### 控制流的代码生成

if/while 用标签和跳转实现：

```
if (cond) { then } else { else }
            ↓
<cond IR>           # 条件表达式结果在栈顶
Jmpf  else_label    # 如果为 false，跳到 else
<then IR>
Jmp   end_label     # 跳过 else 部分
Label else_label
<else IR>
Label end_label
```

### 函数调用约定

```
CALL func    →  将当前 ip 压入 call_stack，跳转到 Label func
RET          →  从 call_stack 弹出返回地址，跳回去
```

## 你需要完成的部分

打开 `src/ir_generator.py`，完成五个方法：

### 1. `generate(program)` — 入口

emit `Jmp("main")`，然后为每个函数 emit `Label(name)` + `_gen_func(func)`。

### 2. `_gen_func(func)` — 函数体

- 参数通过栈传递：为每个参数 emit `Store(param.name)`
- 调用 `_gen_block(func.body)` 生成函数体
- 安全检查：如果最后没有 Ret/Halt，加一个 Halt

### 3. `_gen_block(block)` — 代码块

遍历 `block.stmts`，对每个语句调用 `_gen_stmt()`。

### 4. `_gen_stmt(stmt)` — 语句代码生成

根据语句类型生成对应的 IR 模式。if/while 是最复杂的部分——需要生成标签和跳转指令。

### 5. `_gen_expr(expr)` — 表达式代码生成

递归遍历表达式树，按后缀序生成指令。二元运算符先左后右再算符。

## 提示

- BoolLiteral：用 `Push(1)` 表示 true，`Push(0)` 表示 false
- 一元 `-`：`Push(0) ; gen(operand) ; Sub` (0 - x = -x)
- 一元 `!`：`gen(operand) ; Not` 直接用 Not 指令
- 表达式语句（`ExprStmt`）：生成表达式 IR 后加 `Pop()` 丢弃结果
- `self._new_label("L")` 生成唯一标签名
- `Jmpf` 是条件跳转：弹出栈顶值，如果为 0/False 则跳转

## 验证

```bash
cd tiny-compiler
python -m pytest tests/test_ir.py -v
```

## 思考题

1. 为什么表达式使用后序遍历生成 IR？前序或中序可以吗？
2. `if` 语句的 `else` 分支是可选的——如果不写 `else`，IR 代码结构应该怎么简化？
3. 当前的调用约定中，参数是按什么顺序入栈的？这会影响什么？
