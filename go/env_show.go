// 查看环境变量：打印指定变量的值，或按前缀列出所有匹配变量。
//
// 运行：go run env_show.go [变量名或前缀，不给则列出全部]
package main

import (
	"fmt"
	"os"
	"sort"
	"strings"
)

func main() {
	if len(os.Args) > 1 {
		key := os.Args[1]
		if v, ok := os.LookupEnv(key); ok {
			fmt.Printf("%s=%s\n", key, v)
			return
		}
		var found []string
		for _, kv := range os.Environ() {
			if strings.HasPrefix(kv, key) {
				found = append(found, kv)
			}
		}
		if len(found) == 0 {
			fmt.Println("没有找到变量:", key)
			return
		}
		sort.Strings(found)
		for _, kv := range found {
			fmt.Println(kv)
		}
		return
	}
	env := os.Environ()
	sort.Strings(env)
	for _, kv := range env {
		fmt.Println(kv)
	}
}
