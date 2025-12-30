# HTML to PPTX Converter

A React application that converts HTML/CSS designs to high-fidelity PowerPoint presentations with real-time preview and advanced conversion capabilities.

## Features

- **Real-time Preview**: Dual-panel interface with HTML/CSS editor and 16:9 aspect ratio canvas
- **Three Export Modes**:
  1. Static Image: Convert entire page as single image
  2. Layered Shapes (Recommended): Convert elements as layered shapes
  3. Editable Text: Convert text elements as editable text boxes
- **Smart Styling**: Maps CSS properties to PowerPoint equivalents
- **Gradient Support**: Handles complex CSS gradients
- **Dark Mode UI**: Aesthetically pleasing dark theme

## Architecture

### Core Components

1. **Editor Component**: Monaco Editor for HTML, CSS, and JavaScript
2. **Canvas Component**: Real-time preview in 16:9 aspect ratio
3. **ExportDropdown Component**: Three export options
4. **convertToPptx Utility**: Core conversion logic

### Conversion Logic

The `convertToPptx` function implements three export modes:

#### 1. Static Image Mode
- Converts the entire DOM element to a PNG image using html-to-image
- Adds the image as a full-slide background in PowerPoint

#### 2. Layered Shapes Mode (Recommended)
- Recursively traverses the DOM tree
- Maps CSS properties to PowerPoint equivalents:
  - `background-color` → Shape fill color
  - `border-radius` → Rounded rectangles
  - `color`, `font-size`, `font-weight` → Text styling
  - `z-index` → Element stacking order (via processing order)
- Preserves layout using bounding box calculations

#### 3. Editable Text Mode
- Extracts only text elements (p, h1-h6, span, etc.)
- Converts them to editable PowerPoint text boxes
- Maintains typography and alignment

## Core Algorithm: `convertToPptx` Function

The main conversion function works as follows:

```javascript
export const convertToPptx = async (domElement, exportType = 'layered') => {
  const pptx = new PptxGenJS();
  pptx.layout = 'LAYOUT_16x9'; // Set 16:9 aspect ratio

  switch (exportType) {
    case 'static':
      await convertToStaticImage(pptx, domElement);
      break;
    case 'layered':
      await convertToLayeredShapes(pptx, domElement);
      break;
    case 'editable':
      await convertToEditableText(pptx, domElement);
      break;
  }

  await pptx.writeFile({ fileName: 'converted-presentation.pptx' });
};
```

### Recursive DOM Processing

The core of the conversion is the recursive `processElementTree` function:

```javascript
const processElementTree = async (slide, element, offsetX = 0, offsetY = 0) => {
  if (!element || element.nodeType !== Node.ELEMENT_NODE) return;
  
  // Get element's bounding box relative to the canvas
  const rect = element.getBoundingClientRect();
  const computedStyle = window.getComputedStyle(element);
  
  // Calculate position and size (convert from pixels to inches)
  const x = (rect.left + offsetX) / 96;
  const y = (rect.top + offsetY) / 96;
  const w = rect.width / 96;
  const h = rect.height / 96;
  
  // Process different types of elements
  const tagName = element.tagName.toLowerCase();
  
  // Process text elements
  if (isTextElement(tagName)) {
    const textContent = element.textContent.trim();
    if (textContent) {
      const options = getTextOptions(computedStyle, x, y, w, h);
      slide.addText(textContent, options);
    }
  } 
  // Process shape-like elements
  else if (isShapeElement(element, computedStyle)) {
    const options = getShapeOptions(computedStyle, x, y, w, h);
    slide.addShape(pptx.ShapeType.rect, options);
  }
  
  // Recursively process child elements
  Array.from(element.children).forEach(child => {
    processElementTree(slide, child, offsetX, offsetY);
  });
};
```

### CSS to PowerPoint Mapping

- `font-size`: Converted from pixels to points (px * 0.75)
- `color`: RGB to hex conversion
- `font-weight >= 700`: Bold text
- `font-style === 'italic'`: Italic text
- `text-align`: Left, center, right alignment
- `background-color`: Shape fill color
- `border`: Line properties
- `border-radius`: Rounded rectangles for significant radii

## Setup Instructions

1. Clone the repository
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
4. Open `http://localhost:3000` in your browser

## Dependencies

- `react`: UI library
- `pptxgenjs`: PowerPoint generation
- `@monaco-editor/react`: Code editor
- `html-to-image`: DOM to image conversion
- `tailwindcss`: Styling framework
- `lucide-react`: Icons

## Limitations

- Complex SVG elements may not convert perfectly
- Some CSS3 properties may not have PowerPoint equivalents
- Gradient backgrounds are handled by capturing as images

## Future Enhancements

- SVG vector support
- More sophisticated z-index handling
- Advanced gradient processing
- Animation support
- Template system for common layouts