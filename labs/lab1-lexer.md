# Lab 1: Lexer (词法分析器)

## 学习目标

- 理解编译器前端第一步：将源代码文本转换为 Token 流
- 掌握确定有限自动机 (DFA) 的手工实现
- 理解关键字 vs 标识符的区分
- 掌握双字符前瞻 (lookahead) 技术

## 背景知识

### 词法分析在编译器中做什么？

```
源代码文本: "fn add(a: int, b: int) -> int { return a + b; }"
                    ↓ 词法分析器
Token流: [FN, IDENT("add"), LPAREN, IDENT("a"), COLON, INT, COMMA, ...]
```

词法分析器逐字符扫描源代码，将字符序列切分为有意义的 **词法单元 (Token)**。这个过程也叫 **tokenization** 或 **scanning**。

### Token 的结构

每个 Token 包含：
- `type`: Token 类型（关键字、标识符、数字、符号等）
- `lexeme`: 原始字符串
- `line`, `col`: 位置信息（用于报错）

## 你需要完成的部分

打开 `src/lexer.py`，完成三个方法：

### 1. `next_token()` — 主分发逻辑

这是词法分析器的核心。流程如下：

1. 跳过空白字符（空格、Tab、换行）
2. 如果到达文件末尾，返回 EOF token
3. 根据当前字符决定 token 类型：
   - 字母/下划线 → 调用 `_read_ident()`
   - 数字 → 调用 `_read_number()`
   - 双字符符号（`==`, `!=`, `<=`, `>=`, `&&`, `||`, `->`）需要前瞻一个字符
   - 单字符符号（`+`, `-`, `*`, `/`, `(`, `)` 等）

### 2. `_read_ident()` — 读取标识符/关键字

从当前位置读取一个完整的标识符（字母、数字、下划线），然后用 `KEYWORDS` 字典判断是关键字还是普通标识符。

### 3. `_read_number()` — 读取整数

从当前位置读取连续的数字字符，返回 INTEGER token。

## 提示

- `self._current_char` 返回当前字符（到达末尾时返回 `\0`）
- `self._advance()` 消耗当前字符并移动到下一个
- `self._peek()` 查看下一个字符但不消耗
- `self._skip_whitespace()` 跳过所有空白字符
- `KEYWORDS` 字典将关键字符串映射到对应的 TokenType

## 验证

```bash
cd tiny-compiler
python -m pytest tests/test_lexer.py -v
```

你应该看到所有测试通过：

```
test_integer PASSED
test_identifier PASSED
test_keywords PASSED
...
```

## 思考题

1. 为什么词法分析器要作为独立阶段，而不是在语法分析器中直接处理字符？
2. 如果一个字符无法识别，应该怎么处理？
3. 关键字和标识符在 DFA 中本质上是同一种模式——它们的主要区别是什么？
