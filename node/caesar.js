// 凯撒密码：对字母按指定位数移位加密/解密（只处理英文字母）。
//
// 运行: node caesar.js <文本> <位数> [d 解密，默认加密]
const [text, shiftArg, mode] = process.argv.slice(2);
if (!text || shiftArg === undefined) {
  console.log("用法: node caesar.js <文本> <位数> [d 解密]");
  process.exit(1);
}
let shift = parseInt(shiftArg, 10);
if (mode === "d") shift = -shift;

function shiftChar(ch) {
  const code = ch.charCodeAt(0);
  if (code >= 97 && code <= 122) {
    return String.fromCharCode(((code - 97 + shift) % 26 + 26) % 26 + 97);
  }
  if (code >= 65 && code <= 90) {
    return String.fromCharCode(((code - 65 + shift) % 26 + 26) % 26 + 65);
  }
  return ch;
}
console.log([...text].map(shiftChar).join(""));
