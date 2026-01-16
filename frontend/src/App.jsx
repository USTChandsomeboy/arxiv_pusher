import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import PaperFeed from './components/PaperFeed';
import axios from 'axios';

function App() {
  const [papers, setPapers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filteringToday, setFilteringToday] = useState(false);
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    fetchPapers();
  }, []);

  const fetchPapers = async () => {
    setLoading(true);
    try {
      // In development, Vite proxies /api to localhost:8000
      // In production, served from same origin
      const response = await axios.get('/api/papers');
      setPapers(response.data);
    } catch (error) {
      console.error("Failed to fetch papers", error);
    } finally {
      setLoading(false);
    }
  };

  const handleRefresh = async () => {
    setRefreshing(true);
    try {
      await axios.post('/api/refresh');
      // Poll or wait for update? 
      // For simplicity, wait 5 seconds then re-fetch
      setTimeout(async () => {
         await fetchPapers();
         setRefreshing(false);
      }, 5000);
    } catch (error) {
      console.error("Failed to refresh", error);
      setRefreshing(false);
    }
  };

  const filteredPapers = filteringToday 
    ? papers.filter(p => {
        const today = new Date().toISOString().split('T')[0];
        // Compare paper.published (YYYY-MM-DD) with today
        // Note: Arxiv timezone might differ, logic can be improved
        // Ideally checking if date >= today or similar.
        // For strict "today":
        return p.published === today;
      })
    : papers;

  return (
    <div className="h-screen bg-gray-50 flex flex-col overflow-hidden">
      <Header 
        onRefresh={handleRefresh} 
        refreshing={refreshing}
        filteringToday={filteringToday}
        setFilteringToday={setFilteringToday}
      />
      <main className="flex-grow overflow-hidden relative">
        {loading ? (
             <div className="flex h-full justify-center items-center">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
             </div>
        ) : (
            <PaperFeed papers={filteredPapers} />
        )}
      </main>
    </div>
  );
}

export default App;
