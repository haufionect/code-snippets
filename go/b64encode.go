// Base64 编解码。
//
// 用法:
//     go run b64encode.go encode <文本>
//     go run b64encode.go decode <Base64 文本>
package main

import (
	"encoding/base64"
	"fmt"
	"os"
)

func main() {
	if len(os.Args) != 3 || (os.Args[1] != "encode" && os.Args[1] != "decode") {
		fmt.Printf("用法: %s encode|decode <文本>\n", os.Args[0])
		os.Exit(1)
	}
	if os.Args[1] == "encode" {
		fmt.Println(base64.StdEncoding.EncodeToString([]byte(os.Args[2])))
		return
	}
	decoded, err := base64.StdEncoding.DecodeString(os.Args[2])
	if err != nil {
		fmt.Println("不是有效的 Base64 文本")
		os.Exit(1)
	}
	fmt.Println(string(decoded))
}
