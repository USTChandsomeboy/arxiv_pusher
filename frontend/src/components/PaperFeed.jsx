import React, { useState, useEffect } from 'react';
import PaperCard from './PaperCard';
import { motion, AnimatePresence } from 'framer-motion';
import { ChevronLeft, ChevronRight } from 'lucide-react';

export default function PaperFeed({ papers }) {
  const [currentIndex, setCurrentIndex] = useState(0);

  // Reset index when papers change list (e.g. filtering)
  useEffect(() => {
    setCurrentIndex(0);
  }, [papers]);

  const goToNext = () => {
    if (currentIndex < papers.length - 1) {
      setCurrentIndex(currentIndex + 1);
    }
  };

  const goToPrev = () => {
    if (currentIndex > 0) {
      setCurrentIndex(currentIndex - 1);
    }
  };

  // Keyboard navigation
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.key === 'ArrowRight') goToNext();
      if (e.key === 'ArrowLeft') goToPrev();
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [currentIndex, papers.length]);

  if (papers.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center h-full text-gray-400">
        <p className="text-xl">No papers found.</p>
        <p className="text-sm mt-2">Check your filters or refresh.</p>
      </div>
    );
  }

  const currentPaper = papers[currentIndex];

  return (
    <div className="h-full bg-gray-50 flex items-center justify-center relative px-2 md:px-16 py-4">
      
      {/* Left Navigation Button - Desktop */}
      <button 
        onClick={goToPrev}
        disabled={currentIndex === 0}
        className={`hidden md:flex absolute left-4 z-10 p-4 rounded-full bg-white/80 backdrop-blur shadow-lg border border-gray-100 transition-all transform hover:scale-110 ${
            currentIndex === 0 
            ? 'opacity-30 cursor-not-allowed text-gray-300' 
            : 'text-gray-600 hover:text-indigo-600 cursor-pointer hover:shadow-xl'
        }`}
      >
        <ChevronLeft className="w-8 h-8" />
      </button>

      {/* Main Card Area */}
      <div className="w-full h-full max-w-[95rem] relative"> 
          {/* Page Counter - Floating inside card area or attached */}
          <div className="absolute -top-3 right-0 md:right-4 z-20 -translate-y-full mb-2">
             <span className="bg-gray-200 px-3 py-1 rounded-full text-xs font-bold text-gray-600">
                Paper {currentIndex + 1} / {papers.length}
             </span>
          </div>

          <AnimatePresence mode='wait'>
            <motion.div
                key={currentPaper.id}
                initial={{ opacity: 0, scale: 0.98 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.98 }}
                transition={{ duration: 0.2 }}
                className="w-full h-full"
            >
                <PaperCard paper={currentPaper} />
            </motion.div>
        </AnimatePresence>
      </div>

      {/* Right Navigation Button - Desktop */}
      <button 
        onClick={goToNext}
        disabled={currentIndex === papers.length - 1}
        className={`hidden md:flex absolute right-4 z-10 p-4 rounded-full bg-white/80 backdrop-blur shadow-lg border border-gray-100 transition-all transform hover:scale-110 ${
            currentIndex === papers.length - 1
            ? 'opacity-30 cursor-not-allowed text-gray-300' 
            : 'text-gray-600 hover:text-indigo-600 cursor-pointer hover:shadow-xl'
        }`}
      >
        <ChevronRight className="w-8 h-8" />
      </button>

      {/* Mobile Navigation (Overlay at bottom) */}
       <div className="md:hidden absolute bottom-6 flex space-x-6 z-20">
          <button 
              onClick={goToPrev}
              disabled={currentIndex === 0}
              className={`p-3 rounded-full bg-white shadow-xl border border-gray-100 ${currentIndex === 0 ? 'opacity-50' : ''}`}
          >
              <ChevronLeft className="w-6 h-6" />
          </button>
           <button 
              onClick={goToNext}
              disabled={currentIndex === papers.length - 1}
              className={`p-3 rounded-full bg-white shadow-xl border border-gray-100 ${currentIndex === papers.length - 1 ? 'opacity-50' : ''}`}
          >
              <ChevronRight className="w-6 h-6" />
          </button>
       </div>

    </div>
  );
}
