// 查看环境变量：打印指定变量的值，或按前缀列出所有匹配变量。
//
// 运行: node env_show.js [变量名或前缀，不给则列出全部]
const key = process.argv[2];
if (key) {
  if (key in process.env) {
    console.log(`${key}=${process.env[key]}`);
  } else {
    const found = Object.keys(process.env)
      .filter((k) => k.startsWith(key))
      .sort();
    if (!found.length) {
      console.log(`没有找到变量: ${key}`);
    }
    for (const k of found) {
      console.log(`${k}=${process.env[k]}`);
    }
  }
} else {
  for (const k of Object.keys(process.env).sort()) {
    console.log(`${k}=${process.env[k]}`);
  }
}
