import React, { useState, useEffect, useRef } from 'react';
import Sidebar from './components/Sidebar';
import ContentRenderer from './components/ContentRenderer';
import { Menu, X } from 'lucide-react';
import data from './data.json';

function App() {
  const [selectedTopic, setSelectedTopic] = useState(null);
  const [currentContent, setCurrentContent] = useState(null);
  const [currentTitle, setCurrentTitle] = useState('');
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const mainContentRef = useRef(null);

  // Select first topic by default
  useEffect(() => {
    if (data.modules.length > 0 && data.modules[0].topics.length > 0) {
      handleTopicSelect(data.modules[0].id, 0);
    }
  }, []);

  const handleTopicSelect = (moduleId, topicIndex) => {
    const module = data.modules.find((m) => m.id === moduleId);
    if (module && module.topics[topicIndex]) {
      const topic = module.topics[topicIndex];
      setSelectedTopic({ moduleId, topicIndex });
      setCurrentContent(topic.content);
      setCurrentTitle(topic.title);
      
      // Scroll to top when topic changes
      if (mainContentRef.current) {
        mainContentRef.current.scrollTo({ top: 0, behavior: 'instant' });
      }
    }
  };

  const toggleMobileMenu = () => {
    setIsMobileMenuOpen(!isMobileMenuOpen);
  };

  const closeMobileMenu = () => {
    setIsMobileMenuOpen(false);
  };

  return (
    <div className="flex h-screen overflow-hidden bg-slate-50">
      {/* Mobile Menu Button */}
      <button
        onClick={toggleMobileMenu}
        className="lg:hidden fixed top-4 left-4 z-50 p-2 rounded-lg bg-white shadow-lg border border-slate-200 hover:bg-slate-50"
      >
        {isMobileMenuOpen ? (
          <X className="w-6 h-6 text-slate-700" />
        ) : (
          <Menu className="w-6 h-6 text-slate-700" />
        )}
      </button>

      {/* Mobile Overlay */}
      {isMobileMenuOpen && (
        <div
          className="lg:hidden fixed inset-0 bg-black bg-opacity-50 z-30"
          onClick={closeMobileMenu}
        />
      )}

      {/* Sidebar */}
      <Sidebar
        data={data}
        selectedTopic={selectedTopic}
        onTopicSelect={handleTopicSelect}
        isMobileMenuOpen={isMobileMenuOpen}
        onCloseMobile={closeMobileMenu}
      />

      {/* Main Content */}
      <main ref={mainContentRef} className="flex-1 overflow-y-auto">
        <div className="max-w-4xl mx-auto px-6 py-8 lg:px-12 lg:py-12">
          {currentTitle && (
            <div className="mb-8">
              <h1 className="text-4xl font-bold text-slate-900 mb-2">
                {currentTitle}
              </h1>
              <div className="h-1 w-20 bg-indigo-600 rounded-full" />
            </div>
          )}
          <ContentRenderer content={currentContent} />
        </div>
      </main>
    </div>
  );
}

export default App;

