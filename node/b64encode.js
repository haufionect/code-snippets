#!/usr/bin/env node
// Base64 编解码。
//
// 用法:
//     node b64encode.js encode <文本>
//     node b64encode.js decode <Base64 文本>

const [mode, text] = process.argv.slice(2);
if (process.argv.length !== 4 || (mode !== "encode" && mode !== "decode")) {
  console.log(`用法: ${process.argv[1]} encode|decode <文本>`);
  process.exit(1);
}
if (mode === "encode") {
  console.log(Buffer.from(text).toString("base64"));
} else {
  console.log(Buffer.from(text, "base64").toString());
}
