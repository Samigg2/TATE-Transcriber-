<template>
  <div class="translation-page">
    <div class="container">
      <div class="page-header">
        <h1>Translation</h1>
        <p>Translate text between Tigrinya, Amharic, and English</p>
      </div>

      <div class="translation-container">
        <!-- Source Language Selection -->
        <div class="language-selector">
          <label for="sourceLanguage">Source Language:</label>
          <select 
            id="sourceLanguage" 
            v-model="sourceLanguage"
            @change="onLanguageChange"
            :disabled="isTranslating"
          >
            <option value="ti">Tigrinya</option>
            <option value="am">Amharic</option>
            <option value="en">English</option>
          </select>
        </div>

        <!-- Target Language Selection -->
        <div class="language-selector">
          <label for="targetLanguage">Target Language:</label>
          <select 
            id="targetLanguage" 
            v-model="targetLanguage"
            @change="onLanguageChange"
            :disabled="isTranslating"
          >
            <option value="en">English</option>
            <option value="ti">Tigrinya</option>
            <option value="am">Amharic</option>
          </select>
        </div>

        <!-- Source Text Input -->
        <div class="text-input-section">
          <label for="sourceText">Source Text:</label>
          <textarea
            id="sourceText"
            v-model="sourceText"
            placeholder="Enter text to translate..."
            rows="8"
            :disabled="isTranslating"
            @input="onSourceTextChange"
          ></textarea>
          <div class="text-actions">
            <button 
              @click="clearSourceText" 
              :disabled="!sourceText || isTranslating"
              class="btn btn-secondary"
            >
              Clear
            </button>
            <span class="char-count">{{ sourceText.length }} characters</span>
          </div>
        </div>

        <!-- Translate Button -->
        <div class="translate-actions">
          <button 
            @click="translateText" 
            :disabled="!sourceText || isTranslating || sourceLanguage === targetLanguage"
            class="btn btn-primary"
          >
            <span v-if="isTranslating" class="loading-spinner"></span>
            {{ isTranslating ? 'Translating...' : 'Translate' }}
          </button>
        </div>

        <!-- Translation Results -->
        <div v-if="translationResult" class="translation-results">
          <h3>Translation Result:</h3>
          <div class="result-box">
            <div class="result-header">
              <span class="language-label">{{ getLanguageName(targetLanguage) }}</span>
              <button 
                @click="copyTranslation" 
                class="btn btn-sm btn-secondary"
                title="Copy to clipboard"
              >
                Copy
              </button>
            </div>
            <div class="translated-text">
              {{ translationResult.translatedText }}
            </div>
            <div class="translation-meta">
              <span class="confidence">
                Confidence: {{ (translationResult.confidence * 100).toFixed(1) }}%
              </span>
              <span class="detected-language" v-if="translationResult.detectedLanguage">
                Detected: {{ getLanguageName(translationResult.detectedLanguage) }}
              </span>
            </div>
          </div>
        </div>

        <!-- Error Display -->
        <div v-if="error" class="error-message">
          <p>{{ error }}</p>
        </div>

        <!-- Language Info -->
        <div class="language-info">
          <h3>Supported Languages</h3>
          <div class="language-grid">
            <div class="language-card">
              <h4>🇪🇹 Tigrinya (ti)</h4>
              <p>Official language of Eritrea and Ethiopia</p>
            </div>
            <div class="language-card">
              <h4>🇪🇹 Amharic (am)</h4>
              <p>Official language of Ethiopia</p>
            </div>
            <div class="language-card">
              <h4>🇺🇸 English (en)</h4>
              <p>International language</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { transcriptionService } from '../services/transcription.js'

export default {
  name: 'Translation',
  setup() {
    const sourceLanguage = ref('ti')
    const targetLanguage = ref('en')
    const sourceText = ref('')
    const translationResult = ref(null)
    const isTranslating = ref(false)
    const error = ref('')

    const languageNames = {
      'ti': 'Tigrinya',
      'am': 'Amharic', 
      'en': 'English'
    }

    const getLanguageName = (code) => {
      return languageNames[code] || code
    }

    const onLanguageChange = () => {
      translationResult.value = null
      error.value = ''
    }

    const onSourceTextChange = () => {
      translationResult.value = null
      error.value = ''
    }

    const clearSourceText = () => {
      sourceText.value = ''
      translationResult.value = null
      error.value = ''
    }

    const translateText = async () => {
      if (!sourceText.value.trim()) {
        error.value = 'Please enter text to translate'
        return
      }

      if (sourceLanguage.value === targetLanguage.value) {
        error.value = 'Source and target languages must be different'
        return
      }

      isTranslating.value = true
      error.value = ''

      try {
        const response = await transcriptionService.translateText({
          text: sourceText.value,
          source_language: sourceLanguage.value,
          target_language: targetLanguage.value
        })

        translationResult.value = response.data
      } catch (err) {
        console.error('Translation error:', err)
        error.value = err.response?.data?.error || 'Translation failed. Please try again.'
      } finally {
        isTranslating.value = false
      }
    }

    const copyTranslation = async () => {
      if (translationResult.value?.translatedText) {
        try {
          await navigator.clipboard.writeText(translationResult.value.translatedText)
        } catch (err) {
          console.error('Failed to copy text:', err)
        }
      }
    }

    return {
      sourceLanguage,
      targetLanguage,
      sourceText,
      translationResult,
      isTranslating,
      error,
      getLanguageName,
      onLanguageChange,
      onSourceTextChange,
      clearSourceText,
      translateText,
      copyTranslation
    }
  }
}
</script>

<style scoped>
.translation-page {
  padding: 2rem 0;
}

.page-header {
  text-align: center;
  margin-bottom: 2rem;
}

.page-header h1 {
  color: var(--primary-color);
  margin-bottom: 0.5rem;
}

.page-header p {
  color: var(--text-secondary);
  font-size: 1.1rem;
}

.translation-container {
  max-width: 800px;
  margin: 0 auto;
}

.language-selector {
  margin-bottom: 1.5rem;
}

.language-selector label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: var(--text-primary);
}

.language-selector select {
  width: 100%;
  padding: 0.75rem;
  border: 2px solid var(--border-color);
  border-radius: 8px;
  font-size: 1rem;
  background: var(--bg-primary);
  color: var(--text-primary);
  transition: border-color 0.3s ease;
}

.language-selector select:focus {
  outline: none;
  border-color: var(--primary-color);
}

.text-input-section {
  margin-bottom: 1.5rem;
}

.text-input-section label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: var(--text-primary);
}

.text-input-section textarea {
  width: 100%;
  padding: 1rem;
  border: 2px solid var(--border-color);
  border-radius: 8px;
  font-size: 1rem;
  font-family: inherit;
  background: var(--bg-primary);
  color: var(--text-primary);
  resize: vertical;
  transition: border-color 0.3s ease;
}

.text-input-section textarea:focus {
  outline: none;
  border-color: var(--primary-color);
}

.text-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 0.5rem;
}

.char-count {
  font-size: 0.9rem;
  color: var(--text-secondary);
}

.translate-actions {
  text-align: center;
  margin-bottom: 2rem;
}

.translate-actions .btn {
  padding: 1rem 2rem;
  font-size: 1.1rem;
  min-width: 150px;
}

.loading-spinner {
  display: inline-block;
  width: 16px;
  height: 16px;
  border: 2px solid transparent;
  border-top: 2px solid currentColor;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-right: 0.5rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.translation-results {
  margin-bottom: 2rem;
}

.translation-results h3 {
  color: var(--text-primary);
  margin-bottom: 1rem;
}

.result-box {
  background: var(--bg-secondary);
  border: 2px solid var(--border-color);
  border-radius: 12px;
  padding: 1.5rem;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.language-label {
  font-weight: 600;
  color: var(--primary-color);
  font-size: 1.1rem;
}

.translated-text {
  font-size: 1.1rem;
  line-height: 1.6;
  color: var(--text-primary);
  margin-bottom: 1rem;
  white-space: pre-wrap;
}

.translation-meta {
  display: flex;
  gap: 1rem;
  font-size: 0.9rem;
  color: var(--text-secondary);
}

.confidence {
  color: var(--success-color);
}

.error-message {
  background: var(--error-bg);
  color: var(--error-color);
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 1.5rem;
  border: 1px solid var(--error-color);
}

.language-info {
  margin-top: 3rem;
}

.language-info h3 {
  color: var(--text-primary);
  margin-bottom: 1.5rem;
  text-align: center;
}

.language-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
}

.language-card {
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 1.5rem;
  text-align: center;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.language-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
}

.language-card h4 {
  color: var(--primary-color);
  margin-bottom: 0.5rem;
  font-size: 1.1rem;
}

.language-card p {
  color: var(--text-secondary);
  font-size: 0.9rem;
  margin: 0;
}

.btn-sm {
  padding: 0.5rem 1rem;
  font-size: 0.9rem;
}

@media (max-width: 768px) {
  .translation-page {
    padding: 1rem 0;
  }
  
  .language-grid {
    grid-template-columns: 1fr;
  }
  
  .text-actions {
    flex-direction: column;
    gap: 0.5rem;
    align-items: flex-start;
  }
  
  .translation-meta {
    flex-direction: column;
    gap: 0.5rem;
  }
}
</style>
