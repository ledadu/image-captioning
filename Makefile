.PHONY: help build up down run shell logs clean setup example

# Variables
BATCH_FOLDER ?= batches/batch_example

help:
	@echo "Image Captioning - Available commands:"
	@echo ""
	@echo "  make build              - Build Docker image"
	@echo "  make up                 - Start container"
	@echo "  make down               - Stop container"
	@echo "  make setup              - Complete setup (build + instructions)"
	@echo "  make run                - Run batch captioning (use BATCH_FOLDER=...)"
	@echo "  make shell              - Open shell in container"
	@echo "  make logs               - View container logs"
	@echo "  make example            - Setup example batch"
	@echo "  make clean              - Stop and remove container + image"
	@echo ""
	@echo "Examples:"
	@echo "  make run BATCH_FOLDER=batches/batch1"
	@echo "  make run BATCH_FOLDER=batches/my_images"

build:
	@echo "Building Docker image..."
	docker-compose build
	@echo "Docker image built!"

up:
	@echo "Starting container..."
	docker-compose up -d
	@echo "Container started!"

down:
	@echo "Stopping container..."
	docker-compose down
	@echo "Container stopped!"

setup: build
	@echo ""
	@echo "Setup complete!"
	@echo ""
	@echo "Next steps:"
	@echo "  1. Copy .env.example to .env and add your OpenRouter API key"
	@echo "  2. Create a batch folder (e.g., batches/batch1)"
	@echo "  3. Copy config.example.json to your batch folder as config.json"
	@echo "  4. Put your images in batches/batch1/images/"
	@echo "  5. Run: make run BATCH_FOLDER=batches/batch1"

run:
	@if [ ! -f .env ]; then \
		echo "Error: .env file not found!"; \
		echo "Please copy .env.example to .env and add your API key"; \
		exit 1; \
	fi
	@if [ ! -d "$(BATCH_FOLDER)" ]; then \
		echo "Error: Batch folder '$(BATCH_FOLDER)' not found!"; \
		exit 1; \
	fi
	@echo "Running batch captioning on $(BATCH_FOLDER)..."
	docker-compose run --rm image-captioning python batch_caption.py $(BATCH_FOLDER)

shell:
	@echo "Opening shell in container..."
	docker-compose run --rm image-captioning /bin/bash

logs:
	docker-compose logs -f

example:
	@echo "Setting up example batch..."
	@mkdir -p batches/batch_example/images
	@if [ ! -f batches/batch_example/config.json ]; then \
		cp config.example.json batches/batch_example/config.json; \
		echo "Created batches/batch_example/config.json"; \
	fi
	@if [ ! -f .env ]; then \
		cp .env.example .env; \
		echo "Created .env file - PLEASE ADD YOUR API KEY!"; \
		echo ""; \
		echo "You need to:"; \
		echo "  1. Edit .env and add your OpenRouter API key"; \
		echo "  2. Add images to batches/batch_example/images/"; \
		echo "  3. Run: make run BATCH_FOLDER=batches/batch_example"; \
	else \
		echo "Example batch ready!"; \
		echo "Add images to batches/batch_example/images/ then run:"; \
		echo "  make run BATCH_FOLDER=batches/batch_example"; \
	fi

clean:
	@echo "Removing containers and images..."
	docker-compose down -v
	docker-compose rm -f
	@echo "Cleaned!"
