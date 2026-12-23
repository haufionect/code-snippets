// 判断两个单词是不是变位词（字母相同、顺序不同）。
//
// 用法:
//     go run anagram.go <单词1> <单词2>
package main

import (
	"fmt"
	"os"
	"sort"
	"strings"
)

func norm(s string) string {
	r := []rune(strings.ToLower(s))
	sort.Slice(r, func(i, j int) bool { return r[i] < r[j] })
	return string(r)
}

func main() {
	if len(os.Args) != 3 {
		fmt.Printf("用法: %s <单词1> <单词2>\n", os.Args[0])
		os.Exit(1)
	}
	if norm(os.Args[1]) == norm(os.Args[2]) {
		fmt.Println("是变位词")
	} else {
		fmt.Println("不是变位词")
	}
}
