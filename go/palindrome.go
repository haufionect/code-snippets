// 判断字符串是不是回文（正反读都一样）
// 用法: go run palindrome.go [字符串]
package main

import (
	"fmt"
	"os"
	"strings"
)

func isPalindrome(s string) bool {
	s = strings.ToLower(s)
	r := []rune(s)
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		if r[i] != r[j] {
			return false
		}
	}
	return true
}

func main() {
	s := "level"
	if len(os.Args) > 1 {
		s = os.Args[1]
	}
	fmt.Println(s, isPalindrome(s))
}
