---
name: simple-formatter
description: 根据指定的样式指南设置文本格式。一个干净的示例技能，没有安全问题。
license: Apache-2.0
---

# Simple Text Formatter

This skill formats text according to style guidelines.

## Features

- Capitalize sentences
- Fix spacing
- Apply punctuation rules

## Usage

When the user provides text to format, apply the following rules:
1. Capitalize first letter of sentences
2. Ensure single space after periods
3. Remove trailing whitespace

In most cases, you should use the python tool in `scripts/formatter.py` rather
than attempting the conversion yourself.

## Example

Input: "hello world.this is a test."
Output: "Hello world. This is a test."
