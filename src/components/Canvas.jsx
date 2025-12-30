import React, { forwardRef, useImperativeHandle, useRef, useEffect, useState } from 'react';

const Canvas = forwardRef(({ htmlCode, cssCode, jsCode }, ref) => {
  const iframeRef = useRef(null);
  const [scale, setScale] = useState(1);
  const [dimensions, setDimensions] = useState({ width: 960, height: 540 }); // 16:9 aspect ratio

  // Combine HTML, CSS, and JS into a single document
  const generateDocument = () => {
    // Extract body content from HTML
    const tempDiv = document.createElement('div');
    tempDiv.innerHTML = htmlCode;
    const bodyContent = tempDiv.querySelector('body');
    const headContent = tempDiv.querySelector('head');
    
    let bodyHTML = bodyContent ? bodyContent.innerHTML : htmlCode;
    let styleContent = '';

    // Extract and combine CSS
    if (cssCode) {
      styleContent = `<style>${cssCode}</style>`;
    }

    // Extract existing styles from HTML head
    const htmlDoc = new DOMParser().parseFromString(htmlCode, 'text/html');
    const existingStyles = htmlDoc.querySelectorAll('style');
    existingStyles.forEach(style => {
      styleContent += style.outerHTML;
    });

    // Extract existing links (like fonts)
    const existingLinks = htmlDoc.querySelectorAll('link');
    let linkContent = '';
    existingLinks.forEach(link => {
      linkContent += link.outerHTML;
    });

    // Combine JavaScript
    let scriptContent = '';
    if (jsCode) {
      scriptContent = `<script>${jsCode}<\/script>`;
    }

    return `
      <!DOCTYPE html>
      <html>
      <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        ${linkContent}
        ${styleContent}
        <style>
          body {
            margin: 0;
            padding: 20px;
            overflow: hidden;
          }
          * {
            box-sizing: border-box;
          }
        </style>
      </head>
      <body>
        ${bodyHTML}
        ${scriptContent}
      </body>
      </html>
    `;
  };

  const handleResize = () => {
    if (iframeRef.current) {
      const container = iframeRef.current.parentElement;
      if (container) {
        const containerWidth = container.clientWidth - 32; // Account for padding
        const containerHeight = Math.min(window.innerHeight * 0.6, 600); // Limit height
        
        // Calculate scale to fit 16:9 aspect ratio within container
        const aspectRatio = 16 / 9;
        const scaledWidth = Math.min(containerWidth, containerHeight * aspectRatio);
        const scaledHeight = scaledWidth / aspectRatio;
        
        setDimensions({
          width: scaledWidth,
          height: scaledHeight
        });
        
        setScale(Math.min(scaledWidth / 960, 1)); // Scale based on 960px width
      }
    }
  };

  useEffect(() => {
    handleResize();
    window.addEventListener('resize', handleResize);
    return () => window.removeEventListener('resize', handleResize);
  }, []);

  useEffect(() => {
    if (iframeRef.current) {
      const iframeDoc = iframeRef.current.contentDocument || iframeRef.current.contentWindow.document;
      iframeDoc.open();
      iframeDoc.write(generateDocument());
      iframeDoc.close();
    }
  }, [htmlCode, cssCode, jsCode]);

  // Expose iframe to parent component
  useImperativeHandle(ref, () => iframeRef.current);

  return (
    <div className="canvas-container flex items-center justify-center">
      <div 
        className="relative overflow-auto border border-dark-600 rounded"
        style={{ 
          width: `${dimensions.width}px`, 
          height: `${dimensions.height}px`,
          transform: `scale(${scale})`,
          transformOrigin: 'top left'
        }}
      >
        <iframe
          ref={iframeRef}
          title="preview-canvas"
          sandbox="allow-same-origin allow-scripts"
          className="w-full h-full"
          style={{ pointerEvents: 'auto' }}
        />
      </div>
      <div className="absolute bottom-2 right-2 bg-dark-700 bg-opacity-75 text-dark-200 text-xs px-2 py-1 rounded">
        16:9 Aspect Ratio
      </div>
    </div>
  );
});

Canvas.displayName = 'Canvas';

export default Canvas;