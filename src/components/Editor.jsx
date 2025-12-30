import React, { useState } from 'react';
import MonacoEditor from '@monaco-editor/react';

const Editor = ({ htmlCode, cssCode, jsCode, onHtmlChange, onCssChange, onJsChange }) => {
  const [activeTab, setActiveTab] = useState('html');

  const handleEditorChange = (value, language) => {
    switch (language) {
      case 'html':
        onHtmlChange(value);
        break;
      case 'css':
        onCssChange(value);
        break;
      case 'javascript':
        onJsChange(value);
        break;
      default:
        break;
    }
  };

  const getEditorValue = () => {
    switch (activeTab) {
      case 'html':
        return htmlCode;
      case 'css':
        return cssCode;
      case 'js':
        return jsCode;
      default:
        return '';
    }
  };

  const getCurrentLanguage = () => {
    switch (activeTab) {
      case 'html':
        return 'html';
      case 'css':
        return 'css';
      case 'js':
        return 'javascript';
      default:
        return 'html';
    }
  };

  const handleCurrentEditorChange = (value) => {
    handleEditorChange(value, getCurrentLanguage());
  };

  return (
    <div className="border border-dark-600 rounded-lg overflow-hidden">
      {/* Tab Navigation */}
      <div className="flex border-b border-dark-600 bg-dark-700">
        <button
          className={`px-4 py-2 text-sm font-medium transition-colors ${
            activeTab === 'html'
              ? 'text-white bg-dark-600 border-t border-l border-r border-dark-500 rounded-t-md'
              : 'text-dark-300 hover:text-white hover:bg-dark-700'
          }`}
          onClick={() => setActiveTab('html')}
        >
          HTML
        </button>
        <button
          className={`px-4 py-2 text-sm font-medium transition-colors ${
            activeTab === 'css'
              ? 'text-white bg-dark-600 border-t border-l border-r border-dark-500 rounded-t-md'
              : 'text-dark-300 hover:text-white hover:bg-dark-700'
          }`}
          onClick={() => setActiveTab('css')}
        >
          CSS
        </button>
        <button
          className={`px-4 py-2 text-sm font-medium transition-colors ${
            activeTab === 'js'
              ? 'text-white bg-dark-600 border-t border-l border-r border-dark-500 rounded-t-md'
              : 'text-dark-300 hover:text-white hover:bg-dark-700'
          }`}
          onClick={() => setActiveTab('js')}
        >
          JavaScript
        </button>
      </div>

      {/* Editor Area */}
      <div className="h-96">
        <MonacoEditor
          height="100%"
          language={getCurrentLanguage()}
          value={getEditorValue()}
          onChange={handleCurrentEditorChange}
          theme="vs-dark"
          options={{
            minimap: { enabled: false },
            scrollBeyondLastLine: false,
            fontSize: 14,
            automaticLayout: true,
            wordWrap: 'on',
            lineNumbers: 'on',
            roundedSelection: false,
            scrollBasedViewUpdates: true,
          }}
        />
      </div>
    </div>
  );
};

export default Editor;