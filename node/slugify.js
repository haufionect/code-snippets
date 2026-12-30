// 把标题转成 URL 友好的 slug。
//
// 用法:
//     node slugify.js Hello, World! 2026
//     // hello-world-2026

function slugify(text) {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

const args = process.argv.slice(2);
if (args.length === 0) {
  console.log("用法: node slugify.js <文本...>");
  process.exit(1);
}
console.log(slugify(args.join(" ")));
