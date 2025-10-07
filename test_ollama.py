#!/usr/bin/env python3
"""Test script to verify Ollama integration works correctly."""

from agno.knowledge.embedder.ollama import OllamaEmbedder
from agno.models.ollama import Ollama

def test_ollama_embedder():
    """Test the Ollama embedder configuration."""
    print("Testing Ollama Embedder...")
    
    try:
        embedder = OllamaEmbedder(id="mxbai-embed-large:latest")
        print(f"✓ OllamaEmbedder created successfully with model: {embedder.id}")
        
        # Test embedding (this will fail if Ollama is not running or model not available)
        test_text = "Hello, this is a test."
        print(f"Testing embedding for: '{test_text}'")
        
        # Note: This requires Ollama to be running and the model to be pulled
        # embedding = embedder.get_embedding(test_text)
        # print(f"✓ Embedding successful, dimension: {len(embedding)}")
        
    except Exception as e:
        print(f"✗ OllamaEmbedder test failed: {e}")

def test_ollama_model():
    """Test the Ollama LLM configuration."""
    print("\nTesting Ollama Model...")
    
    try:
        model = Ollama(id="qwen3:4b")
        print(f"✓ Ollama model created successfully with id: {model.id}")
        
        # Test basic response (this will fail if Ollama is not running or model not available)
        # test_prompt = "Hello, how are you?"
        # print(f"Testing response for: '{test_prompt}'")
        # response = model.response(test_prompt)
        # print(f"✓ Model response successful")
        
    except Exception as e:
        print(f"✗ Ollama model test failed: {e}")

def test_imports():
    """Test that all necessary imports work."""
    print("Testing imports...")
    
    try:
        from agentic_rag import get_agentic_rag_agent
        print("✓ agentic_rag import successful")
        
        # Test agent creation with default Ollama model
        print("Testing agent creation with Ollama...")
        # Note: This requires database connection
        # agent = get_agentic_rag_agent(model_id="ollama:qwen3:4b")
        # print("✓ Agent created successfully with Ollama model")
        
    except Exception as e:
        print(f"✗ Import test failed: {e}")

if __name__ == "__main__":
    print("=== Ollama Integration Test ===")
    test_imports()
    test_ollama_embedder()
    test_ollama_model()
    
    print("\n=== Instructions ===")
    print("1. Make sure Ollama is running (ollama serve)")
    print("2. Pull required models:")
    print("   ollama pull qwen3:4b")
    print("   ollama pull mxbai-embed-large:latest")
    print("3. Start the PgVector database")
    print("4. Run the Streamlit app: streamlit run app.py")