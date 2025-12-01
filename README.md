# Image Captioning with OpenRouter

Automatically generate text descriptions for your images using the OpenRouter API.

## 🚀 Quick Installation

```bash
# 1. Complete setup (build Docker image)
make setup

# 2. Configure your API key
cp .env.example .env
# Edit .env and add your OpenRouter API key
```

## 🐳 Prerequisites

- Docker
- Docker Compose

## 📁 Project Structure

```
image-captioning/
├── batch_caption.py          # Main script
├── requirements.txt          # Python dependencies
├── Makefile                  # Make commands
├── config.example.json       # Example configuration
├── .env.example              # Example environment variables
└── batches/                  # Folder for your batches
    ├── batch1/              # Example batch
    │   ├── config.json      # Batch configuration
    │   └── images/          # Your images here
    │       ├── photo1.jpg
    │       ├── photo1.txt   # ← Automatically generated
    │       └── photo2.png
    └── batch2/              # Another possible batch
        ├── config.json
        └── images/
```

## 🎯 Usage

### 1. Create a new batch

```bash
# Create the structure
mkdir -p batches/my_batch/images

# Copy the configuration file
cp config.example.json batches/my_batch/config.json

# Edit the configuration (optional)
nano batches/my_batch/config.json
```

### 2. Batch Configuration

Edit `batches/my_batch/config.json`:

```json
{
  "model": "openai/gpt-4o",
  "prompt": "Describe this image in detail. Focus on the main subjects, colors, composition, and atmosphere."
}
```

**Available models:**
- `openai/gpt-4o` - Best quality
- `anthropic/claude-3.5-sonnet` - Detailed descriptions
- `google/gemini-pro-vision` - Budget-friendly alternative
- See all models on [OpenRouter](https://openrouter.ai/models)

### 3. Add your images

```bash
# Copy your images to the folder
cp ~/my_photos/*.jpg batches/my_batch/images/
```

### 4. Run the processing

```bash
# Process all images
make run BATCH_FOLDER=batches/my_batch

# Or directly with Docker Compose
docker-compose run --rm image-captioning python batch_caption.py batches/my_batch

# Skip already processed images
docker-compose run --rm image-captioning python batch_caption.py batches/my_batch --skip-existing
```

## 📋 Available Make Commands

```bash
make help              # Show help
make setup             # Build Docker image
make build             # Build Docker image
make up                # Start the container
make down              # Stop the container
make run               # Run the processing
make shell             # Open a shell in the container
make logs              # Show logs
make example           # Set up an example batch
make clean             # Remove the container and image
```

## 🔧 Advanced Configuration

### Environment Variables (.env)

```bash
OPENROUTER_API_KEY=sk-or-v1-...
```

### Prompt Customization

You can create different prompts for different use cases:

**For artistic descriptions:**
```json
{
  "model": "anthropic/claude-3.5-sonnet",
  "prompt": "Provide an artistic description of this image, focusing on mood, lighting, and emotional impact."
}
```

**For cataloging:**
```json
{
  "model": "openai/gpt-4o",
  "prompt": "Catalog this image with precise details: objects, colors, text visible, brand names, and relevant metadata."
}
```

**For SEO:**
```json
{
  "model": "openai/gpt-4o",
  "prompt": "Create an SEO-friendly description of this image in 150 characters max, including relevant keywords."
}
```

## 📝 Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- BMP (.bmp)
- WebP (.webp)

## 💡 Usage Examples

### Process multiple batches

```bash
# Batch 1: Product photos
make run BATCH_FOLDER=batches/products

# Batch 2: Art photos
make run BATCH_FOLDER=batches/art

# Batch 3: Nature photos
make run BATCH_FOLDER=batches/nature
```

### Typical Workflow

```bash
# 1. Initial setup (once)
make build
cp .env.example .env
# Add your API key in .env

# 2. For each new project
mkdir -p batches/project1/images
cp config.example.json batches/project1/config.json
# Adjust the prompt if needed
cp ~/photos/* batches/project1/images/

# 3. Run the processing
make run BATCH_FOLDER=batches/project1

# 4. Check the results
cat batches/project1/images/photo1.txt
```

### Development and Debug

```bash
# Open a shell in the container
make shell

# View logs in real-time
make logs

# Rebuild after code modification
make build
```

## 🐛 Troubleshooting

**Error: OPENROUTER_API_KEY not found**
- Check that the `.env` file exists
- Verify the API key is correctly formatted

**Error: config.json not found**
- Make sure you copied `config.example.json` to your batch folder
- The file must be named exactly `config.json`

**Error: No images found**
- Check that your images are in `batches/your_batch/images/`
- Verify the file extensions (jpg, png, etc.)

**Rate limiting**
- OpenRouter has rate limits depending on your plan
- Use `--skip-existing` to resume after an interruption

**Docker Error**
- Make sure Docker and Docker Compose are installed
- Check that the Docker service is started: `sudo systemctl start docker`
- Give permissions to your user: `sudo usermod -aG docker $USER` (then log back in)

## 📊 Costs

Costs depend on the model used. See [OpenRouter Pricing](https://openrouter.ai/docs#pricing) for current rates.

Example for GPT-4o:
- ~$0.005 per image (may vary depending on size and prompt)

## 🔗 Useful Links

- [OpenRouter](https://openrouter.ai/)
- [OpenRouter Documentation](https://openrouter.ai/docs)
- [Available Models](https://openrouter.ai/models)
- [OpenRouter Examples](https://github.com/OpenRouterTeam/openrouter-examples)

## 📄 License

This project is free to use for your personal and commercial needs.
