import PptxGenJS from 'pptxgenjs';
import { toPng } from 'html-to-image';

// Main conversion function
export const convertToPptx = async (domElement, exportType = 'layered') => {
  const pptx = new PptxGenJS();
  
  // Set slide size to 16:9 aspect ratio (10" x 5.625")
  pptx.layout = 'LAYOUT_16x9';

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
    default:
      await convertToLayeredShapes(pptx, domElement);
  }

  // Generate and download the presentation
  await pptx.writeFile({ fileName: 'converted-presentation.pptx' });
};

// Mode 1: Convert entire page as static image
const convertToStaticImage = async (pptx, domElement) => {
  const slide = pptx.addSlide();
  
  try {
    // Convert the DOM element to a PNG image
    const dataUrl = await toPng(domElement, { 
      cacheBust: true,
      backgroundColor: '#ffffff'
    });
    
    // Add image to slide
    slide.addImage({
      path: dataUrl,
      x: 0,
      y: 0,
      w: '100%',
      h: '100%',
    });
  } catch (error) {
    console.error('Error converting to static image:', error);
    // Fallback: add a text box with error message
    slide.addText('Error converting to image', {
      x: 1,
      y: 1,
      w: 8,
      h: 2,
      fontSize: 18,
      color: 'FF0000',
    });
  }
};

// Mode 2: Convert elements as layered shapes (recommended)
const convertToLayeredShapes = async (pptx, domElement) => {
  const slide = pptx.addSlide();
  
  try {
    // Process all elements recursively
    await processElementTree(slide, domElement, 0, 0);
  } catch (error) {
    console.error('Error converting to layered shapes:', error);
    slide.addText('Error converting to layered shapes', {
      x: 1,
      y: 1,
      w: 8,
      h: 2,
      fontSize: 18,
      color: 'FF0000',
    });
  }
};

// Mode 3: Convert text elements as editable text boxes
const convertToEditableText = async (pptx, domElement) => {
  const slide = pptx.addSlide();
  
  try {
    // Extract and convert only text elements
    await processTextElements(slide, domElement, 0, 0);
  } catch (error) {
    console.error('Error converting to editable text:', error);
    slide.addText('Error converting to editable text', {
      x: 1,
      y: 1,
      w: 8,
      h: 2,
      fontSize: 18,
      color: 'FF0000',
    });
  }
};

// Recursive function to process DOM element tree
const processElementTree = async (slide, element, offsetX = 0, offsetY = 0) => {
  if (!element || element.nodeType !== Node.ELEMENT_NODE) return;
  
  // Get element's bounding box relative to the canvas
  const rect = element.getBoundingClientRect();
  const computedStyle = window.getComputedStyle(element);
  
  // Calculate position and size (convert from pixels to inches)
  // PowerPoint uses inches as the default unit (1 inch = 96 pixels in standard resolution)
  const x = (rect.left + offsetX) / 96;
  const y = (rect.top + offsetY) / 96;
  const w = rect.width / 96;
  const h = rect.height / 96;
  
  // Skip if element is too small
  if (w < 0.01 || h < 0.01) return;
  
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
  // Process shape-like elements (divs with background, borders, etc.)
  else if (isShapeElement(element, computedStyle)) {
    const options = getShapeOptions(computedStyle, x, y, w, h);
    slide.addShape(pptx.ShapeType.rect, options);
  }
  
  // Recursively process child elements
  Array.from(element.children).forEach(child => {
    processElementTree(slide, child, offsetX, offsetY);
  });
};

// Function to process only text elements for editable mode
const processTextElements = async (slide, element, offsetX = 0, offsetY = 0) => {
  if (!element || element.nodeType !== Node.ELEMENT_NODE) return;
  
  const tagName = element.tagName.toLowerCase();
  
  if (isTextElement(tagName)) {
    const rect = element.getBoundingClientRect();
    const computedStyle = window.getComputedStyle(element);
    
    const x = (rect.left + offsetX) / 96;
    const y = (rect.top + offsetY) / 96;
    const w = rect.width / 96;
    const h = rect.height / 96;
    
    if (w >= 0.01 && h >= 0.01) {
      const textContent = element.textContent.trim();
      if (textContent) {
        const options = getTextOptions(computedStyle, x, y, w, h);
        slide.addText(textContent, options);
      }
    }
  }
  
  // Recursively process child elements
  Array.from(element.children).forEach(child => {
    processTextElements(slide, child, offsetX, offsetY);
  });
};

// Helper function to determine if an element is a text element
const isTextElement = (tagName) => {
  return ['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'span', 'div', 'li', 'a', 'td', 'th'].includes(tagName);
};

// Helper function to determine if an element should be treated as a shape
const isShapeElement = (element, computedStyle) => {
  const tagName = element.tagName.toLowerCase();
  
  // Elements that are typically shapes
  if (['div', 'section', 'article', 'header', 'footer', 'aside', 'main', 'figure'].includes(tagName)) {
    // Check if it has visual properties that make it a shape
    const backgroundColor = computedStyle.backgroundColor;
    const backgroundImage = computedStyle.backgroundImage;
    const borderColor = computedStyle.borderColor;
    const borderWidth = computedStyle.borderWidth;
    const borderRadius = computedStyle.borderRadius;
    
    return (
      backgroundColor !== 'rgba(0, 0, 0, 0)' || // Has background color
      backgroundImage !== 'none' || // Has background image
      (borderWidth && borderWidth !== '0px') || // Has border
      (borderRadius && borderRadius !== '0px') // Has border radius
    );
  }
  
  return false;
};

// Helper function to get text options from computed styles
const getTextOptions = (computedStyle, x, y, w, h) => {
  const options = {
    x: x,
    y: y,
    w: w,
    h: h,
    fontSize: parseInt(computedStyle.fontSize) * 0.75, // Convert px to pt (roughly)
    color: rgbToHex(computedStyle.color),
    bold: computedStyle.fontWeight >= 700,
    italic: computedStyle.fontStyle === 'italic',
    margin: 0.05, // Add some margin
  };
  
  // Handle text alignment
  switch (computedStyle.textAlign) {
    case 'center':
      options.align = 'center';
      break;
    case 'right':
      options.align = 'right';
      break;
    case 'left':
      options.align = 'left';
      break;
  }
  
  return options;
};

// Helper function to get shape options from computed styles
const getShapeOptions = (computedStyle, x, y, w, h) => {
  const options = {
    x: x,
    y: y,
    w: w,
    h: h,
    fill: {
      color: rgbToHex(computedStyle.backgroundColor),
    },
  };
  
  // Handle border
  if (computedStyle.borderTopWidth && computedStyle.borderTopWidth !== '0px') {
    options.line = {
      color: rgbToHex(computedStyle.borderColor),
      width: parseInt(computedStyle.borderTopWidth) / 96, // Convert to inches
    };
  }
  
  // Handle border radius (convert to percentage)
  if (computedStyle.borderRadius && computedStyle.borderRadius !== '0px') {
    const borderRadius = computedStyle.borderRadius;
    if (borderRadius.includes('%')) {
      options.shape = pptx.ShapeType.roundRect;
    } else {
      // For pixel values, we'll use a rounded rectangle if the radius is significant
      const radiusValue = parseInt(borderRadius);
      if (radiusValue > 2) {
        options.shape = pptx.ShapeType.roundRect;
      }
    }
  }
  
  // Handle gradient backgrounds
  if (computedStyle.backgroundImage && computedStyle.backgroundImage.includes('gradient')) {
    // For gradients, we'll capture the element as an image
    options.data = computedStyle.backgroundImage;
  }
  
  return options;
};

// Helper function to convert RGB color to hex
const rgbToHex = (rgbColor) => {
  // Handle named colors and hex values directly
  if (rgbColor.startsWith('#')) return rgbColor.substring(1);
  if (window.colors && window.colors[rgbColor]) return window.colors[rgbColor];
  
  // Parse RGB format: rgb(r, g, b) or rgba(r, g, b, a)
  const match = rgbColor.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*[\d.]+)?\)/);
  if (match) {
    const r = parseInt(match[1]).toString(16).padStart(2, '0');
    const g = parseInt(match[2]).toString(16).padStart(2, '0');
    const b = parseInt(match[3]).toString(16).padStart(2, '0');
    return r + g + b;
  }
  
  // Default to black if unable to parse
  return '000000';
};

// Special handling for gradient backgrounds
const handleGradientBackground = async (element, pptx, slide, x, y, w, h) => {
  try {
    // For elements with gradient backgrounds, capture them as images
    const dataUrl = await toPng(element, { 
      cacheBust: true,
      backgroundColor: '#ffffff'
    });
    
    slide.addImage({
      path: dataUrl,
      x: x,
      y: y,
      w: w,
      h: h,
    });
  } catch (error) {
    console.error('Error processing gradient background:', error);
  }
};