# Lesson 12: AI-Powered iPhone Information Assistant

A beginner-friendly Python application that demonstrates how to create an AI agent that can answer questions about iPhone products by scraping Apple's website and using advanced AI models.

## 🚀 What This Project Does

This application combines several powerful technologies to create an intelligent assistant:

1. **Web Scraping**: Uses Firecrawl to extract clean content from Apple's iPhone product pages
2. **AI Agent**: Creates a specialized AI assistant using Pydantic AI framework
3. **Prompt Management**: Uses Langfuse to manage and track AI prompts
4. **Multiple AI Models**: Accesses various AI models through OpenRouter

## 📋 Prerequisites

Before running this application, you'll need:

- Python 3.8 or higher
- API keys for the following services:
  - **Firecrawl**: For web scraping
  - **OpenRouter**: For accessing AI models
  - **Langfuse**: For prompt management and tracking

## 🛠️ Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cohort4
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # or if using uv
   uv sync
   ```

3. **Set up environment variables**
   - Copy `env.sample` to `.env`
   - Fill in your API keys:
     ```
     FIRECRAWL_API_KEY=your_firecrawl_api_key
     OPENROUTER_API_KEY=your_openrouter_api_key
     LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
     LANGFUSE_SECRET_KEY=your_langfuse_secret_key
     LANGFUSE_HOST=https://cloud.langfuse.com
     ```

4. **Run the application**
   ```bash
   python main.py
   ```

## 📖 How It Works

The application follows these steps:

1. **Initialize Services**: Connects to Langfuse and Firecrawl
2. **Scrape Content**: Extracts iPhone 17 Pro information from Apple's website
3. **Configure AI Model**: Sets up Google's Gemini 2.5 Flash Lite model
4. **Create AI Agent**: Builds a specialized iPhone assistant
5. **Process Question**: Combines scraped content with user questions
6. **Get Answer**: AI agent provides intelligent responses

## 🎯 Example Usage

The application asks: *"What is the price range of the iPhone 17 Pro?"*

The AI agent analyzes the scraped Apple website content and provides an accurate answer based solely on the available information.

## 📚 Key Technologies

- **[Pydantic AI](https://ai.pydantic.dev/)**: Modern AI agent framework
- **[Firecrawl](https://docs.firecrawl.dev/)**: Web scraping service
- **[Langfuse](https://langfuse.com/)**: Prompt management and AI observability
- **[OpenRouter](https://openrouter.ai/)**: Access to multiple AI models

## 🔧 Useful Documentation Links

- [Firecrawl Scraping Features](https://docs.firecrawl.dev/features/scrape)
- [Pydantic AI Models](https://ai.pydantic.dev/models/openai/#built-in-tools)
- [Pydantic AI Agents](https://ai.pydantic.dev/agents/)
- [Multi-Agent Applications](https://ai.pydantic.dev/multi-agent-applications/#agent-delegation)

## 📝 Prompts Configuration

The application uses two main prompts managed in Langfuse:

### System Prompt (`agent_iphone17_pro_sys_prompt`)
```
**ROLE:** iPhone Specialist
**INSTRUCTIONS:**
1. Analyze the provided [[QUESTION]]
2. Search *only* within the [[CONTEXT]] for the answer
3. If a direct answer is found, provide it concisely
4. If the answer cannot be found or fully derived from the [[CONTEXT]], respond exactly with "I don't know"
5. Do not use external knowledge
6. When answering questions, please always answer in complete sentence in traditional chinese. Be policy and friendly.
```

### User Prompt (`agent_iphone17_pro_user_prompt`)
```
[[CONTEXT]]
{{context}}

[[QUESTION]]
{{question}}
```

## 🎓 Learning Objectives

This project helps beginners understand:
- How to integrate multiple AI services
- Web scraping with modern tools
- AI agent creation and management
- Prompt engineering best practices
- Environment variable management
- API integration patterns

## 🎯 Cursor IDE Rules

This repository includes specific Cursor rule files in `.cursor/rules/` to enhance the development experience:

### 📁 Rule Files

1. **`python-basic-rules.mdc`** (Always Applied)
   - **Purpose**: Core Python and FastAPI development guidelines
   - **Key Features**:
     - Expert Python/FastAPI best practices for scalable API development
     - Functional programming approach (prefer functions over classes)
     - Comprehensive error handling with early returns and guard clauses
     - Performance optimization with async operations and caching
     - RORO pattern (Receive an Object, Return an Object)
     - Type safety with Pydantic models and type hints
     - File structure guidelines and naming conventions

2. **`python-uv-project-management.mdc`** (Conditional)
   - **Purpose**: Strict dependency management using `uv` package manager
   - **Key Features**:
     - Enforces exclusive use of `uv` for all Python dependencies
     - Provides commands for adding, removing, and syncing packages
     - Script dependency management guidelines
     - Prevents use of `pip`, `pip-tools`, or `poetry`

### 🎯 Benefits

These rules ensure:
- **Consistent Code Quality**: Automated enforcement of best practices
- **Proper Dependency Management**: Standardized package management workflow
- **Better Performance**: Optimized for async operations and scalability
- **Type Safety**: Comprehensive type checking and validation
- **Maintainability**: Clear structure and error handling patterns

The rules are automatically applied when using Cursor IDE, helping maintain high-quality, production-ready code.

## 🤝 Contributing

This is a learning project for Venturenix Class Cohort 4. Feel free to experiment and improve the code!