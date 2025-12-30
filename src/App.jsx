import React, { useState, useRef } from 'react';
import Editor from './components/Editor';
import Canvas from './components/Canvas';
import ExportDropdown from './components/ExportDropdown';
import { convertToPptx } from './utils/convertToPptx';

const App = () => {
  const [htmlCode, setHtmlCode] = useState(`<!DOCTYPE html>
<html>
<head>
  <style>
    body {
      margin: 0;
      padding: 20px;
      font-family: Arial, sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    
    .container {
      background: rgba(255, 255, 255, 0.9);
      border-radius: 15px;
      padding: 30px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
      max-width: 600px;
      text-align: center;
    }
    
    h1 {
      color: #333;
      margin-bottom: 20px;
    }
    
    p {
      color: #666;
      line-height: 1.6;
    }
    
    .btn {
      background: #667eea;
      color: white;
      padding: 12px 24px;
      border: none;
      border-radius: 25px;
      cursor: pointer;
      margin-top: 20px;
      transition: all 0.3s ease;
    }
    
    .btn:hover {
      background: #764ba2;
      transform: translateY(-2px);
      box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
    }
  </style>
</head>
<body>
  <div class="container">
    <h1>Welcome to HTML to PPTX Converter</h1>
    <p>This is a sample HTML content that will be converted to PowerPoint.</p>
    <p>You can edit this code in the editor to see real-time preview.</p>
    <button class="btn">Click Me</button>
  </div>
</body>
</html>`);
  const [cssCode, setCssCode] = useState(`body {
  margin: 0;
  padding: 20px;
  font-family: Arial, sans-serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}

.container {
  background: rgba(255, 255, 255, 0.9);
  border-radius: 15px;
  padding: 30px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
  max-width: 600px;
  text-align: center;
}

h1 {
  color: #333;
  margin-bottom: 20px;
}

p {
  color: #666;
  line-height: 1.6;
}

.btn {
  background: #667eea;
  color: white;
  padding: 12px 24px;
  border: none;
  border-radius: 25px;
  cursor: pointer;
  margin-top: 20px;
  transition: all 0.3s ease;
}

.btn:hover {
  background: #764ba2;
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}`);

  const [jsCode, setJsCode] = useState(`// Define aiData object for data-driven templates
const aiData = {
  title: "HTML to PPTX Converter",
  description: "Convert your HTML/CSS designs to PowerPoint with high fidelity",
  features: [
    "Real-time preview",
    "Layered conversion",
    "Text editing support",
    "Gradient handling"
  ]
};`);

  const canvasRef = useRef(null);

  const handleExport = async (exportType) => {
    if (canvasRef.current) {
      await convertToPptx(canvasRef.current, exportType);
    }
  };

  return (
    <div className="min-h-screen bg-dark-900 text-white p-4">
      <div className="max-w-7xl mx-auto">
        <header className="mb-8">
          <h1 className="text-3xl font-bold text-center mb-2">HTML to PPTX Converter</h1>
          <p className="text-center text-dark-400">Convert HTML/CSS designs to high-fidelity PowerPoint presentations</p>
        </header>

        <div className="flex flex-col lg:flex-row gap-6">
          {/* Editor Panel */}
          <div className="flex-1">
            <div className="bg-dark-800 rounded-lg p-4 mb-4">
              <div className="flex justify-between items-center mb-2">
                <h2 className="text-xl font-semibold">Editor</h2>
                <ExportDropdown onExport={handleExport} />
              </div>
              
              <Editor 
                htmlCode={htmlCode}
                cssCode={cssCode}
                jsCode={jsCode}
                onHtmlChange={setHtmlCode}
                onCssChange={setCssCode}
                onJsChange={setJsCode}
              />
            </div>
          </div>

          {/* Canvas Panel */}
          <div className="flex-1">
            <div className="bg-dark-800 rounded-lg p-4">
              <h2 className="text-xl font-semibold mb-4">Preview (16:9)</h2>
              <Canvas 
                ref={canvasRef}
                htmlCode={htmlCode}
                cssCode={cssCode}
                jsCode={jsCode}
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default App;