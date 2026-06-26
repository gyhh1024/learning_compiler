# Lab 5: Semantic Analysis (语义分析)

## 学习目标

- 理解符号表 (Symbol Table) 的作用和实现
- 掌握嵌套作用域 (nested scopes) 的管理
- 理解类型检查的基本算法
- 理解编译器中的 "两遍扫描" 模式

## 背景知识

### 语义分析做什么？

语法分析确认了代码的**结构**是正确的，语义分析确认代码的**含义**是正确的：

```python
# 语法正确 —— 符合 MiniLang 语法
fn main() { x: int = true; }  # ← 语义错误：bool 不能赋值给 int

# 语法正确
fn main() { print add(1, 2); }  # ← 语义错误：add 未定义
```

语义分析检查：
- 变量/函数是否在使用前声明
- 类型是否匹配
- 函数调用的参数数量和类型是否正确

### 符号表：作用域栈

符号表用**栈**来管理嵌套作用域：

```
           ┌──────────────────┐
global:    │ main: func       │   ← 最外层
           ├──────────────────┤
fn main(): │ x: var (int)     │   ← main 函数作用域
           ├──────────────────┤
block:     │ y: var (int)     │   ← 内层代码块作用域
           └──────────────────┘
```

- `enter_scope()` → push 一个新的空作用域
- `exit_scope()` → pop 当前作用域
- `define()` → 在当前作用域中添加符号
- `resolve()` → 从里到外查找符号

### 两遍扫描

为什么需要两遍？看这个例子：

```rust
fn foo() { bar(); }  // foo 调用 bar — 但 bar 还没被声明
fn bar() { ... }     // bar 在这里声明
```

第一遍：收集所有函数签名（名称 + 参数类型 + 返回类型）
第二遍：检查每个函数体（此时所有函数名都已记录）

## 你需要完成的部分

### Part A: `src/symbol_table.py`

完成 `SymbolTable` 的四个方法：

1. **`enter_scope()`** — push 空 dict 到 `self.scopes`
2. **`exit_scope()`** — pop `self.scopes` 的最后一个元素
3. **`define(name, type_name, kind, param_types)`** — 在当前作用域（`self.scopes[-1]`）中添加新 Symbol；如果已存在则报错
4. **`resolve(name)`** — 从 `self.scopes` 的最后往前遍历（`reversed()`），返回找到的第一个匹配

### Part B: `src/semantic.py`

完成 `SemanticAnalyzer` 的五个方法：

1. **`analyze(program)`** — 两遍扫描的入口
2. **`_check_func_decl(func)`** — 检查函数体（设作用域、定义参数、检查 body）
3. **`_check_block(block)`** — 遍历检查每个语句
4. **`_check_stmt(stmt)`** — 根据语句类型分派
5. **`_check_expr(expr) → str`** — 检查表达式，返回类型字符串

## 提示

- `self.errors.append(msg)` 记录错误，不要立即抛异常——这样可以一次性报告所有错误
- `_check_expr()` 遇到错误时返回 `"int"` 作为 fallback，避免连锁报错
- 嵌套 Block 语句需要 `enter_scope()` / `exit_scope()`
- 检查函数调用时，用 `symbol.param_types` 和 `symbol.type_name` 来验证参数和返回类型

## 验证

### 符号表单元测试
```bash
cd tiny-compiler
python -m pytest tests/test_semantic.py::TestSymbolTable -v
```

### 语义分析测试
```bash
python -m pytest tests/test_semantic.py -v -k "TestSemantic"
```

## 思考题

1. 为什么 Block 需要创建新作用域，而 if/while 不需要（在 MiniLang 中，条件表达式的变量应该只在条件内部可见吗）？
2. 如果 MiniLang 支持函数重载（同名不同参数类型），符号表需要怎么改？
3. 两遍扫描能解决"相互递归"（A 调用 B，B 调用 A）的问题吗？为什么？
