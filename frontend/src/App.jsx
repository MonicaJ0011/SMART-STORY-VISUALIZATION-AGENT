import React, { useState } from 'react';
import './index.css';

function App() {
    const [storyName, setStoryName] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handleVisualize = async () => {
        if (!storyName) return;
        setLoading(true);
        setError(null);
        setResult(null);

        try {
            const response = await fetch('/api/visualize', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ story_name: storyName }),
            });
            const data = await response.json();
            if (data.status === 'success') {
                setResult(data.data);
            } else {
                setError(data.detail || 'Failed to visualize story');
            }
        } catch (err) {
            setError('Connection to backend failed');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="container" style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto' }}>
            <header style={{ textAlign: 'center', marginBottom: '4rem', animation: 'fadeIn 1s ease-out' }}>
                <h1 style={{ fontSize: '4rem', fontWeight: '800', background: 'linear-gradient(to right, #6366f1, #f43f5e)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent', marginBottom: '1rem' }}>
                    StoryViz
                </h1>
                <p style={{ color: '#94a3b8', fontSize: '1.2rem' }}>Autonomous Cinematic Story Visualization Agent</p>
            </header>

            <section className="glass" style={{ padding: '2rem', marginBottom: '3rem', display: 'flex', gap: '1rem', alignItems: 'center' }}>
                <input
                    type="text"
                    placeholder="Enter a story or book name..."
                    value={storyName}
                    onChange={(e) => setStoryName(e.target.value)}
                    style={{ flex: 1, padding: '1rem 1.5rem', background: 'rgba(255,255,255,0.05)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '12px', color: '#fff', fontSize: '1.1rem', outline: 'none' }}
                    onKeyPress={(e) => e.key === 'Enter' && handleVisualize()}
                />
                <button
                    onClick={handleVisualize}
                    disabled={loading}
                    style={{ padding: '1rem 2.5rem', background: 'linear-gradient(45deg, #6366f1, #4f46e5)', border: 'none', borderRadius: '12px', color: '#fff', fontWeight: '600', cursor: 'pointer', transition: 'all 0.3s ease', opacity: loading ? 0.7 : 1 }}
                >
                    {loading ? 'Agent Researching...' : 'Visualize'}
                </button>
            </section>

            {error && (
                <div style={{ color: '#f43f5e', textAlign: 'center', marginBottom: '2rem', padding: '1rem', background: 'rgba(244, 63, 94, 0.1)', borderRadius: '12px' }}>
                    {error}
                </div>
            )}

            {loading && (
                <div style={{ textAlign: 'center', padding: '4rem' }}>
                    <div style={{ width: '60px', height: '60px', border: '5px solid rgba(99, 102, 241, 0.1)', borderTop: '5px solid #6366f1', borderRadius: '50%', animation: 'spin 1s linear infinite', margin: '0 auto mb-2rem' }}></div>
                    <p style={{ marginTop: '2rem', color: '#94a3b8', animation: 'pulse 2s infinite' }}>
                        The agent is browsing Wikipedia, extracting scenes, and planning visualizations...
                    </p>
                </div>
            )}

            {result && (
                <div className="results" style={{ animation: 'fadeIn 1s ease-out' }}>
                    <div className="glass" style={{ padding: '2rem', marginBottom: '2rem' }}>
                        <h2 style={{ marginBottom: '1rem', color: '#6366f1' }}>Agent Analysis</h2>
                        <div style={{ whiteSpace: 'pre-wrap', lineHeight: '1.6', color: '#cbd5e1' }}>
                            {typeof result === 'string' ? result : JSON.stringify(result, null, 2)}
                        </div>
                    </div>

                    <p style={{ textAlign: 'center', color: '#94a3b8', fontStyle: 'italic' }}>
                        Tip: If image generation failed due to credits, you will see the prompts and error details in the report above.
                    </p>
                </div>
            )}

            <style>{`
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
      `}</style>
        </div>
    );
}

export default App;
