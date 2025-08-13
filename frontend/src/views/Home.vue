<template>
  <div class="home fade-in">
    <div class="hero-section">
      <h1>Welcome to Transcriber</h1>
      <p class="hero-subtitle">Professional transcription and translation for Tigrinya and Amharic</p>
      <div class="hero-features">
        <div class="feature">
          <div class="feature-icon">🎤</div>
          <h3>Audio Transcription</h3>
          <p>Upload audio files and get accurate transcriptions using Whisper AI</p>
        </div>
        <div class="feature">
          <div class="feature-icon">🌐</div>
          <h3>Translation</h3>
          <p>Translate between Tigrinya, Amharic, and English seamlessly</p>
        </div>
        <div class="feature">
          <div class="feature-icon">✏️</div>
          <h3>Interactive Editing</h3>
          <p>Edit transcriptions with word-level highlighting and audio sync</p>
        </div>
      </div>
    </div>

    <div class="quick-actions">
      <h2>Get Started</h2>
      <div class="action-buttons">
        <router-link to="/transcription" class="btn btn-primary">
          Start Transcription
        </router-link>
        <router-link to="/translation" class="btn btn-secondary">
          Start Translation
        </router-link>
      </div>
    </div>

    <div class="features-grid">
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">Supported Languages</h3>
        </div>
        <ul class="feature-list">
          <li><strong>Tigrinya (ትግርኛ)</strong> - Native transcription and translation</li>
          <li><strong>Amharic (አማርኛ)</strong> - Native transcription and translation</li>
          <li><strong>English</strong> - Translation target language</li>
        </ul>
      </div>

      <div class="card">
        <div class="card-header">
          <h3 class="card-title">Audio Formats</h3>
        </div>
        <ul class="feature-list">
          <li>MP3, WAV, M4A, FLAC</li>
          <li>OGG, AAC, and more</li>
          <li>Up to 100MB file size</li>
        </ul>
      </div>

      <div class="card">
        <div class="card-header">
          <h3 class="card-title">Key Features</h3>
        </div>
        <ul class="feature-list">
          <li>Word-level timing and highlighting</li>
          <li>Audio playback synchronization</li>
          <li>Editable transcription text</li>
          <li>Confidence scores</li>
          <li>Local processing (no data sent to cloud)</li>
        </ul>
      </div>

      <div class="card">
        <div class="card-header">
          <h3 class="card-title">How It Works</h3>
        </div>
        <ol class="feature-list">
          <li>Upload your audio file</li>
          <li>Select the source language</li>
          <li>Get accurate transcription with timestamps</li>
          <li>Edit and refine the text</li>
          <li>Translate to English if needed</li>
        </ol>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Home'
}
</script>

<style scoped>
.hero-section {
  text-align: center;
  margin-bottom: 3rem;
}

.hero-section h1 {
  font-size: 3rem;
  margin-bottom: 1rem;
  background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.hero-subtitle {
  font-size: 1.2rem;
  color: var(--gray-600);
  margin-bottom: 2rem;
}

.hero-features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
}

.feature {
  text-align: center;
  padding: 1.5rem;
  background: var(--white);
  border-radius: var(--border-radius);
  box-shadow: var(--box-shadow);
}

.feature-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.feature h3 {
  margin-bottom: 0.5rem;
  color: var(--gray-800);
}

.feature p {
  color: var(--gray-600);
  line-height: 1.5;
}

.quick-actions {
  text-align: center;
  margin-bottom: 3rem;
}

.action-buttons {
  display: flex;
  gap: 1rem;
  justify-content: center;
  margin-top: 1rem;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.feature-list {
  list-style: none;
  padding: 0;
}

.feature-list li {
  padding: 0.5rem 0;
  border-bottom: 1px solid var(--gray-200);
  color: var(--gray-700);
}

.feature-list li:last-child {
  border-bottom: none;
}

.feature-list ol {
  padding-left: 1.5rem;
}

.feature-list ol li {
  border-bottom: none;
  padding: 0.25rem 0;
}

@media (max-width: 768px) {
  .hero-section h1 {
    font-size: 2rem;
  }
  
  .hero-features {
    grid-template-columns: 1fr;
  }
  
  .action-buttons {
    flex-direction: column;
    align-items: center;
  }
  
  .features-grid {
    grid-template-columns: 1fr;
  }
}
</style> 