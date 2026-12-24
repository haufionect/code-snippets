// 游程编码（RLE）：连续重复字符压缩成 字符+次数。
//
// 用法:
//     go run rle.go encode aaabbc
//     // a3b2c1
//     go run rle.go decode a3b2c1
//     // aaabbc
package main

import (
	"fmt"
	"os"
	"regexp"
	"strconv"
	"strings"
)

func encode(text string) string {
	if text == "" {
		return ""
	}
	var b strings.Builder
	runChar := text[0]
	runLen := 1
	for i := 1; i < len(text); i++ {
		if text[i] == runChar {
			runLen++
		} else {
			fmt.Fprintf(&b, "%c%d", runChar, runLen)
			runChar = text[i]
			runLen = 1
		}
	}
	fmt.Fprintf(&b, "%c%d", runChar, runLen)
	return b.String()
}

var pairRe = regexp.MustCompile(`(.)(\d+)`)

func decode(text string) string {
	return pairRe.ReplaceAllStringFunc(text, func(m string) string {
		parts := pairRe.FindStringSubmatch(m)
		n, _ := strconv.Atoi(parts[2])
		return strings.Repeat(parts[1], n)
	})
}

func main() {
	if len(os.Args) != 3 || (os.Args[1] != "encode" && os.Args[1] != "decode") {
		fmt.Println("用法: rle encode|decode <文本>")
		os.Exit(1)
	}
	if os.Args[1] == "encode" {
		fmt.Println(encode(os.Args[2]))
	} else {
		fmt.Println(decode(os.Args[2]))
	}
}
