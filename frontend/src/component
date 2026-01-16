import React from 'react';
import { ExternalLink, User, Sparkles } from 'lucide-react';

export default function PaperCard({ paper }) {
  // Parsing AI Insight into sections if possible, 
  // or just displaying it nicely.
  // Assuming the backend returns markdown-ish text.
  
  return (
    <article className="h-full bg-white rounded-2xl shadow-xl border border-gray-100 overflow-hidden flex flex-col md:flex-row">
      
      {/* LEFT COLUMN: Metadata & Abstract */}
      <div className="md:w-5/12 p-8 overflow-y-auto border-r border-gray-100 bg-gray-50/50 flex flex-col">
        <div className="mb-6">
            <div className="flex items-center space-x-2 mb-4">
                <span className="inline-flex items-center px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wide bg-indigo-100 text-indigo-700">
                    {paper.topic || 'Arxiv'}
                </span>
                <span className="text-sm text-gray-400 font-medium">
                    {paper.published}
                </span>
            </div>

            <h1 className="text-2xl md:text-3xl font-extrabold text-gray-900 leading-tight mb-4 tracking-tight">
                <a 
                    href={paper.url} 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    className="hover:text-indigo-600 transition-colors group"
                >
                    {paper.title}
                </a>
            </h1>

            <div className="flex flex-wrap items-center gap-2 text-sm text-gray-600 mb-6">
                <User className="w-4 h-4 text-gray-400" />
                {paper.authors.map((author, i) => (
                    <span key={i} className="bg-white px-2 py-1 rounded border border-gray-200">
                        {author}
                    </span>
                ))}
            </div>

            <div className="mb-6">
                <h3 className="text-xs font-bold text-gray-400 uppercase tracking-wider mb-3">Abstract</h3>
                <p className="text-gray-700 leading-relaxed text-sm md:text-base text-justify">
                    {paper.summary}
                </p>
            </div>

            <div className="mt-auto pt-6">
                <a 
                    href={paper.url} 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    className="inline-flex items-center justify-center w-full px-4 py-3 border border-transparent text-sm font-medium rounded-lg text-white bg-indigo-600 hover:bg-indigo-700 shadow-sm transition-all hover:shadow-lg"
                >
                    Read Full Paper
                    <ExternalLink className="w-4 h-4 ml-2" />
                </a>
            </div>
        </div>
      </div>

      {/* RIGHT COLUMN: AI Insight */}
      <div className="md:w-7/12 bg-white flex flex-col h-full overflow-hidden relative">
        <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500"></div>
        
        <div className="p-8 h-full overflow-y-auto custom-scrollbar">
            <div className="flex items-center mb-6 text-indigo-900">
                <div className="p-2 bg-indigo-50 rounded-lg mr-3">
                    <Sparkles className="w-5 h-5 text-indigo-600" />
                </div>
                <h2 className="text-xl font-bold tracking-tight">AI Research Report</h2>
            </div>
            
            {paper.ai_interpretation ? (
                 <div className="prose prose-indigo max-w-none prose-headings:font-bold prose-h3:text-indigo-900 prose-p:text-gray-600 prose-strong:text-gray-900">
                    {/* Render raw text safely. In a real app, use react-markdown */}
                    {paper.ai_interpretation.split('\n').map((line, i) => {
                        // Simple parser for the structured output we prompted
                        if (line.trim().startsWith('**') && line.trim().endsWith('**')) {
                             return <h3 key={i} className="mt-6 mb-3 text-lg">{line.replace(/\*\*/g, '')}</h3>;
                        }
                        if (line.trim().startsWith('**') && line.includes(':**')) {
                             // Handle "**1. Title:** content" lines
                             const parts = line.split(':**');
                             if (parts.length > 1) {
                                return (
                                    <div key={i} className="mt-4">
                                        <h4 className="font-bold text-gray-800 mb-1">{parts[0].replace(/\*\*/g, '')}</h4>
                                        <p>{parts[1]}</p>
                                    </div>
                                )
                             }
                        }
                        if (line.trim() === '') return <br key={i} />;
                        return <p key={i} className="mb-2 leading-relaxed">{line}</p>;
                    })}
                 </div>
            ) : (
                <div className="flex flex-col items-center justify-center h-64 text-gray-400 space-y-4">
                    <div className="animate-pulse flex space-x-2">
                        <div className="h-2 w-2 bg-indigo-400 rounded-full animate-bounce"></div>
                        <div className="h-2 w-2 bg-indigo-400 rounded-full animate-bounce delay-75"></div>
                        <div className="h-2 w-2 bg-indigo-400 rounded-full animate-bounce delay-150"></div>
                    </div>
                    <p>Generating deep insight...</p>
                </div>
            )}
        </div>
      </div>
    </article>
  );
}
