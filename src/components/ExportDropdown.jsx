import React, { useState } from 'react';
import { Download, ChevronDown, Image, Layers, Type } from 'lucide-react';

const ExportDropdown = ({ onExport }) => {
  const [isOpen, setIsOpen] = useState(false);

  const exportOptions = [
    {
      id: 'static',
      label: '整页截图',
      description: 'Convert entire page as single image',
      icon: Image,
      type: 'static'
    },
    {
      id: 'layered',
      label: '元素分层',
      description: 'Convert elements as layered shapes (Recommended)',
      icon: Layers,
      type: 'layered'
    },
    {
      id: 'editable',
      label: '文字可编辑',
      description: 'Convert text elements as editable text boxes',
      icon: Type,
      type: 'editable'
    }
  ];

  const handleExport = (type) => {
    onExport(type);
    setIsOpen(false);
  };

  return (
    <div className="relative">
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-md transition-colors focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-dark-800"
      >
        <Download size={18} />
        导出
        <ChevronDown size={16} className={`transition-transform ${isOpen ? 'rotate-180' : ''}`} />
      </button>

      {isOpen && (
        <div className="absolute right-0 mt-2 w-72 bg-dark-700 border border-dark-600 rounded-md shadow-lg z-10 overflow-hidden">
          <div className="py-1">
            {exportOptions.map((option) => {
              const IconComponent = option.icon;
              return (
                <button
                  key={option.id}
                  onClick={() => handleExport(option.type)}
                  className="w-full text-left px-4 py-3 flex items-start gap-3 hover:bg-dark-600 transition-colors"
                >
                  <IconComponent size={20} className="text-blue-400 mt-0.5" />
                  <div className="flex-1 text-left">
                    <div className="text-white font-medium">{option.label}</div>
                    <div className="text-dark-400 text-sm">{option.description}</div>
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      )}

      {/* Backdrop when dropdown is open */}
      {isOpen && (
        <div 
          className="fixed inset-0 z-0" 
          onClick={() => setIsOpen(false)}
        />
      )}
    </div>
  );
};

export default ExportDropdown;