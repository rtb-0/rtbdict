// Command merge writes r0/datasets/content/1.0.json from the IAB Content Taxonomies.
// r0/datasets/adproduct/1.0.json is written by r0/datasets/adproduct/build.py.
package main

import (
	"fmt"
	"os"
	"path/filepath"
)

func main() {
	root, err := moduleRoot()
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	content, err := buildContent(root)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	contentPath := filepath.Join(root, "r0", "datasets", "content", "1.0.json")
	if err := writeDoc(contentPath, content); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	fmt.Printf("content nodes=%d roots=%d placements=%d\n", content.Meta.CategoryCount, content.Meta.RootCount, len(content.Meta.Placements))
}
