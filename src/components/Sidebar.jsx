import React, { useState } from 'react';
import { ChevronDown, ChevronRight, BookOpen } from 'lucide-react';

const Sidebar = ({ data, selectedTopic, onTopicSelect, isMobileMenuOpen, onCloseMobile }) => {
  const [expandedModules, setExpandedModules] = useState([data.modules[0]?.id]);

  const toggleModule = (moduleId) => {
    setExpandedModules(prev =>
      prev.includes(moduleId)
        ? prev.filter(id => id !== moduleId)
        : [...prev, moduleId]
    );
  };

  const handleTopicClick = (moduleId, topicIndex) => {
    onTopicSelect(moduleId, topicIndex);
    if (onCloseMobile) {
      onCloseMobile();
    }
  };

  return (
    <aside
      className={`
        fixed lg:static inset-y-0 left-0 z-40
        w-80 bg-white border-r border-slate-200 overflow-y-auto
        transform transition-transform duration-300 ease-in-out
        ${isMobileMenuOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'}
      `}
    >
      <div className="p-6 border-b border-slate-200">
        <div className="flex items-center gap-3">
          <BookOpen className="w-8 h-8 text-indigo-600" />
          <div>
            <h1 className="text-xl font-bold text-slate-900">{data.meta.title}</h1>
            <p className="text-xs text-slate-500">v{data.meta.version}</p>
          </div>
        </div>
      </div>

      <nav className="p-4">
        {data.modules.map((module) => {
          const isExpanded = expandedModules.includes(module.id);
          return (
            <div key={module.id} className="mb-2">
              <button
                onClick={() => toggleModule(module.id)}
                className="w-full flex items-center justify-between p-3 rounded-lg hover:bg-slate-50 transition-colors text-left"
              >
                <span className="font-semibold text-slate-700 text-sm">
                  {module.category}
                </span>
                {isExpanded ? (
                  <ChevronDown className="w-4 h-4 text-slate-400" />
                ) : (
                  <ChevronRight className="w-4 h-4 text-slate-400" />
                )}
              </button>

              {isExpanded && (
                <div className="ml-2 mt-1 space-y-1">
                  {module.topics.map((topic, topicIndex) => {
                    const isSelected =
                      selectedTopic?.moduleId === module.id &&
                      selectedTopic?.topicIndex === topicIndex;
                    return (
                      <button
                        key={topicIndex}
                        onClick={() => handleTopicClick(module.id, topicIndex)}
                        className={`
                          w-full text-left px-4 py-2 rounded-md text-sm transition-colors
                          ${
                            isSelected
                              ? 'bg-indigo-50 text-indigo-700 font-medium'
                              : 'text-slate-600 hover:bg-slate-50 hover:text-slate-900'
                          }
                        `}
                      >
                        {topic.title}
                      </button>
                    );
                  })}
                </div>
              )}
            </div>
          );
        })}
      </nav>
    </aside>
  );
};

export default Sidebar;

