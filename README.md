# TinyCompiler — xv6 风格的编译器学习实验

> 通过填空的方式，从零构建一个完整编译器。

## 这是什么？

TinyCompiler 是一个**编译器构造的教学项目**，模仿 MIT 6.1810 (xv6) 的实验风格。你不需要从零开始——框架代码、数据结构、测试都已经准备好了。你的任务是**填完关键函数**，让编译器一步步工作起来。

## MiniLang 语言

你要实现的编译器编译 MiniLang——一个麻雀虽小五脏俱全的编程语言：

```rust
fn fib(n: int) -> int {
    if (n < 2) {
        return n;
    }
    return fib(n - 1) + fib(n - 2);
}

fn main() {
    print fib(10);  // 输出: 55
}
```

**支持的特性：**
- `int` 和 `bool` 类型
- 算术运算符：`+` `-` `*` `/` `%`
- 比较运算符：`==` `!=` `<` `>` `<=` `>=`
- 逻辑运算符：`&&` `||` `!`
- `if`/`else` 分支
- `while` 循环
- 函数定义和调用（支持递归）
- 词法作用域（`{}` 创建新作用域）
- `print` 内置函数

## 编译器架构

```
源代码 → [词法分析器] → Token流 → [语法分析器] → AST → [语义分析] → IR → [虚拟机] → 输出
```

## 7 个实验

| Lab | 主题 | 你要填的文件 | 学什么 |
|-----|------|-------------|--------|
| 1 | 词法分析 | `lexer.py` | DFA、字符流 → Token流 |
| 2 | 表达式解析 | `parser.py` | Pratt解析、优先级、结合性 |
| 3 | 语句解析 | `parser.py` | 递归下降、控制流AST |
| 4 | 函数解析 | `parser.py` | 完整程序解析 |
| 5 | 语义分析 | `symbol_table.py`, `semantic.py` | 作用域、符号表、类型检查 |
| 6 | IR生成 | `ir_generator.py` | AST→栈式指令、控制流翻译 |
| 7 | 虚拟机 | `vm.py` | 取指-执行循环、函数调用栈 |

## 快速开始

### 环境要求

- Python 3.10+
- pytest

```bash
pip install pytest
```

### 开始第一个实验

1. 阅读 `labs/lab1-lexer.md`
2. 打开 `src/lexer.py`，找到 `TODO: YOUR CODE HERE` 标记
3. 实现标记的函数
4. 运行测试验证：

```bash
cd tiny-compiler
python -m pytest tests/test_lexer.py -v
```

### 运行编译器

完成所有实验后：

```bash
python src/compiler.py examples/fibonacci.mini
# 输出: 55

python src/compiler.py examples/factorial.mini
# 输出: 120

# 查看编译器内部运作
python src/compiler.py examples/fibonacci.mini --debug
```

## 项目结构

```
tiny-compiler/
├── README.md
├── conftest.py              # pytest 配置
├── src/
│   ├── tokens.py            # Token 类型定义 (已提供)
│   ├── lexer.py             # Lab 1: 词法分析器
│   ├── ast_nodes.py         # AST 节点定义 (已提供)
│   ├── parser.py            # Lab 2-4: 语法分析器
│   ├── symbol_table.py      # Lab 5: 符号表
│   ├── semantic.py          # Lab 5: 语义分析
│   ├── ir_ops.py            # IR 指令定义 (已提供)
│   ├── ir_generator.py      # Lab 6: IR 生成器
│   ├── vm.py                # Lab 7: 虚拟机
│   └── compiler.py          # 主驱动 (已提供)
├── tests/
│   ├── test_lexer.py
│   ├── test_parser.py
│   ├── test_parser_full.py
│   ├── test_semantic.py
│   ├── test_ir.py
│   └── test_vm.py
├── labs/                    # 实验文档
│   ├── lab1-lexer.md
│   ├── lab2-expr.md
│   ├── lab3-stmts.md
│   ├── lab4-funcs.md
│   ├── lab5-semantic.md
│   ├── lab6-ir-gen.md
│   └── lab7-vm.md
└── examples/                # MiniLang 示例程序
    ├── fibonacci.mini
    ├── factorial.mini
    └── sum_loop.mini
```

## 学习路线图

```
Lab 1 ──→ Lab 2 ──→ Lab 3 ──→ Lab 4 ──→ Lab 5 ──→ Lab 6 ──→ Lab 7
(词法)    (表达式)   (语句)     (函数)     (语义)     (IR)      (VM)
                                                      ↓
                                              完整编译器可运行!
```

每个实验都建立在前一个实验的基础上。建议按顺序完成，不要跳过。

## 致谢

实验设计灵感来源于 MIT 6.1810 (xv6) 操作系统实验。
