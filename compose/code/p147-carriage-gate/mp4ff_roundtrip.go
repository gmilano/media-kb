package main

// p147: round-trip an ISO-BMFF file through Eyevinn/mp4ff and report whether a
// C2PA 'uuid' box survives decode->encode. Control for the ffmpeg result.

import (
	"bytes"
	"fmt"
	"os"

	"github.com/Eyevinn/mp4ff/mp4"
)

var c2pa = []byte{0xd8, 0xfe, 0xc3, 0xd6, 0x1b, 0x0e, 0x48, 0x3c, 0x92, 0x97, 0x58, 0x28, 0x87, 0x7e, 0xc4, 0x81}

func main() {
	in := os.Args[1]
	out := os.Args[2]
	raw, err := os.ReadFile(in)
	if err != nil {
		panic(err)
	}
	f, err := mp4.DecodeFile(bytes.NewReader(raw))
	if err != nil {
		fmt.Println("DECODE ERROR:", err)
		os.Exit(1)
	}
	var buf bytes.Buffer
	if err := f.Encode(&buf); err != nil {
		fmt.Println("ENCODE ERROR:", err)
		os.Exit(1)
	}
	os.WriteFile(out, buf.Bytes(), 0o644)
	fmt.Printf("input bytes       : %d (C2PA uuid present: %v)\n", len(raw), bytes.Contains(raw, c2pa))
	fmt.Printf("re-encoded bytes  : %d (C2PA uuid present: %v)\n", buf.Len(), bytes.Contains(buf.Bytes(), c2pa))
	fmt.Printf("byte-identical    : %v\n", bytes.Equal(raw, buf.Bytes()))
	fmt.Printf("misplaced boxes   : %v\n", f.MisplacedBoxes)
}
