// 检查主机连通：对给定的主机做 TCP 连接测试（默认 80 端口）。
//
// 运行：go run ping_host.go <主机> [端口，默认 80] [超时秒，默认 3]
package main

import (
	"fmt"
	"net"
	"os"
	"strconv"
	"time"
)

func main() {
	if len(os.Args) < 2 {
		fmt.Println("用法: ping_host <主机> [端口] [超时秒]")
		os.Exit(1)
	}
	host := os.Args[1]
	port := "80"
	if len(os.Args) > 2 {
		port = os.Args[2]
	}
	timeout := 3 * time.Second
	if len(os.Args) > 3 {
		if v, err := strconv.Atoi(os.Args[3]); err == nil && v > 0 {
			timeout = time.Duration(v) * time.Second
		}
	}
	conn, err := net.DialTimeout("tcp", net.JoinHostPort(host, port), timeout)
	if err != nil {
		fmt.Printf("%s:%s 不通：%v\n", host, port, err)
		return
	}
	conn.Close()
	fmt.Printf("%s:%s 连通\n", host, port)
}
