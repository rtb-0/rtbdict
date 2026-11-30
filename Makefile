.PHONY: tidy test bench lint gen-r0 gen-r0-adproduct gen-iab help

.DEFAULT_GOAL := help

tidy: ## go mod tidy
	go mod tidy

test: ## go test ./...
	go test ./...

bench: ## benchmarks only, with memory stats
	go test -bench=. -benchmem -run=^$$ ./...

lint: ## go vet ./...
	go vet ./...

gen-r0: ## generate r0 dictionaries from r0/datasets
	go run ./r0/cmd/gendict

gen-r0-adproduct: ## rebuild r0/datasets/adproduct/1.0.json, then the r0 dictionaries
	python3 -I r0/datasets/adproduct/build.py
	go run ./r0/cmd/gendict

gen-iab: ## generate iab dictionaries from iab/datasets
	go run ./iab/cmd/gendict
	go run ./iab/cmd/genlight

help: ## show this help
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z0-9_-]+:.*?## / {printf "  %-18s %s\n", $$1, $$2}' $(MAKEFILE_LIST)
