import React from 'react';
import { RefreshCw, BookOpen, Calendar } from 'lucide-react';

export default function Header({ onRefresh, refreshing, filteringToday, setFilteringToday }) {
  return (
    <header className="bg-white border-b border-gray-200 z-10 flex-shrink-0">
      <div className="mx-auto px-6 h-16 flex items-center justify-between">
        <div className="flex items-center space-x-3">
          <div className="bg-indigo-600 p-2 rounded-lg">
            <BookOpen className="w-5 h-5 text-white" />
          </div>
          <h1 className="text-xl font-bold text-gray-900 tracking-tight hidden md:block">
            Arxiv<span className="text-indigo-600">Daily</span>
          </h1>
        </div>

        <div className="flex items-center space-x-4">
          <button
            onClick={() => setFilteringToday(!filteringToday)}
            className={`flex items-center space-x-2 px-3 py-1.5 rounded-md text-sm font-medium transition-colors ${
              filteringToday 
                ? 'bg-indigo-50 text-indigo-700 ring-1 ring-indigo-200' 
                : 'text-gray-600 hover:bg-gray-100'
            }`}
          >
            <Calendar className="w-4 h-4" />
            <span>{filteringToday ? 'Showing Today' : 'Show All'}</span>
          </button>

          <button
            onClick={onRefresh}
            disabled={refreshing}
            className={`flex items-center space-x-2 px-4 py-2 rounded-md text-sm font-medium text-white transition-all ${
              refreshing 
                ? 'bg-indigo-400 cursor-not-allowed' 
                : 'bg-indigo-600 hover:bg-indigo-700 shadow-sm hover:shadow'
            }`}
          >
            <RefreshCw className={`w-4 h-4 ${refreshing ? 'animate-spin' : ''}`} />
            <span>{refreshing ? 'Updating...' : 'Refresh Papers'}</span>
          </button>
        </div>
      </div>
    </header>
  );
}
