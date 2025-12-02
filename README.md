# Java Full Stack Learning Path - LMS Documentation Website

A modern, interactive Learning Management System (LMS) style documentation website built with React and Tailwind CSS. This application provides a comprehensive guide covering Core Java, Spring Boot, SQL, and System Design.

## Features

✨ **Dynamic Content Rendering**
- Text paragraphs with optimal line height
- Code blocks with syntax highlighting (Java, SQL, etc.)
- One-click copy button for code snippets
- Clean, striped tables
- Bulleted lists

📱 **Responsive Design**
- Desktop: Side-by-side sidebar and content layout
- Mobile: Hamburger menu with smooth slide-out navigation
- Modern color palette (slate/gray for text, blue/indigo for accents)

🎨 **Modern UI/UX**
- Collapsible module categories
- Active state highlighting
- Smooth transitions and animations
- Clean, professional design

## Getting Started

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm run dev
```

3. Open your browser and navigate to `http://localhost:5173`

### Build for Production

```bash
npm run build
```

The production-ready files will be in the `dist` directory.

## Project Structure

```
java2026/
├── src/
│   ├── components/
│   │   ├── Sidebar.jsx          # Collapsible navigation sidebar
│   │   ├── ContentRenderer.jsx  # Dynamic content type renderer
│   │   └── CodeBlock.jsx        # Code syntax highlighter with copy
│   ├── data.json                # Learning content data
│   ├── App.jsx                  # Main application component
│   ├── main.jsx                 # Application entry point
│   └── index.css                # Global styles with Tailwind
├── index.html
├── package.json
├── vite.config.js
└── tailwind.config.js
```

## Content Structure

The content is structured in JSON format with the following types:

- **text**: Readable paragraphs
- **code**: Syntax-highlighted code blocks
- **list**: Bulleted lists
- **table**: Striped tables with headers and rows

## Technologies Used

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **react-syntax-highlighter** - Code syntax highlighting
- **lucide-react** - Beautiful icons

## License

This project is open source and available for educational purposes.

