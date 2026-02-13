"""
Vector store service using ChromaDB with Gemini embeddings.
"""

import chromadb
from chromadb.config import Settings as ChromaSettings
from typing import List, Dict, Optional
from loguru import logger
import google.generativeai as genai

from app.config import settings


class VectorStoreService:
    """
    Vector store service for storing and retrieving document chunks.
    Uses ChromaDB with Gemini embeddings.
    """
    
    def __init__(self):
        """Initialize ChromaDB client and Gemini."""
        # Configure Gemini
        genai.configure(api_key=settings.gemini_api_key)
        
        # Initialize ChromaDB
        self.client = chromadb.PersistentClient(
            path=settings.chroma_persist_directory,
            settings=ChromaSettings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        
        logger.info(f"ChromaDB initialized at: {settings.chroma_persist_directory}")
    
    def get_or_create_collection(self, collection_name: str):
        """
        Get or create a ChromaDB collection.
        
        Args:
            collection_name: Name of the collection (e.g., section vector store ID)
            
        Returns:
            ChromaDB collection
        """
        try:
            collection = self.client.get_or_create_collection(
                name=collection_name,
                metadata={"description": f"Vector store for {collection_name}"}
            )
            logger.info(f"Using collection: {collection_name}")
            return collection
        except Exception as e:
            logger.error(f"Error creating collection {collection_name}: {e}")
            raise
    
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings using Gemini.
        
        Args:
            texts: List of text strings to embed
            
        Returns:
            List of embedding vectors
        """
        try:
            embeddings = []
            
            # Gemini API for embeddings
            # Correct model name: gemini-embedding-001 (not embedding-001 or text-embedding-004)
            for text in texts:
                # Use the correct Gemini embedding model
                result = genai.embed_content(
                    model="models/gemini-embedding-001",  # Correct model name
                    content=text,
                    task_type="retrieval_document"
                )
                embeddings.append(result['embedding'])
            
            logger.info(f"Generated {len(embeddings)} embeddings")
            return embeddings
        
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            raise
    
    def add_documents(
        self,
        collection_name: str,
        chunks: List[Dict],
        material_id: int,
        section_id: int
    ) -> List[str]:
        """
        Add document chunks to vector store.
        
        Args:
            collection_name: Collection name (section's vector store ID)
            chunks: List of chunk dictionaries
            material_id: ID of the material being stored
            section_id: ID of the section
            
        Returns:
            List of document IDs
        """
        if not chunks:
            logger.warning("No chunks to add")
            return []
        
        try:
            collection = self.get_or_create_collection(collection_name)
            
            # Prepare data
            texts = [chunk['text'] for chunk in chunks]
            ids = [f"material_{material_id}_chunk_{i}" for i in range(len(chunks))]
            
            # Generate embeddings
            embeddings = self.generate_embeddings(texts)
            
            # Prepare metadata
            metadatas = [
                {
                    "material_id": material_id,
                    "section_id": section_id,
                    "chunk_index": chunk['chunk_index'],
                    "char_count": chunk['char_count'],
                    **chunk.get('metadata', {})
                }
                for chunk in chunks
            ]
            
            # Add to collection
            collection.add(
                ids=ids,
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas
            )
            
            logger.info(f"Added {len(chunks)} documents to collection {collection_name}")
            return ids
        
        except Exception as e:
            logger.error(f"Error adding documents to vector store: {e}")
            raise
    
    def query_documents(
        self,
        collection_name: str,
        query_text: str,
        n_results: int = 5,
        section_id: Optional[int] = None
    ) -> Dict:
        """
        Query documents from vector store.
        
        Args:
            collection_name: Collection name
            query_text: Query text
            n_results: Number of results to return
            section_id: Optional section ID to filter by
            
        Returns:
            Query results
        """
        try:
            collection = self.get_or_create_collection(collection_name)
            
            # Generate query embedding
            query_embedding = self.generate_embeddings([query_text])[0]
            
            # Build where clause
            where = {"section_id": section_id} if section_id else None
            
            # Query
            results = collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=where
            )
            
            logger.info(f"Retrieved {len(results['documents'][0])} results from {collection_name}")
            return results
        
        except Exception as e:
            logger.error(f"Error querying vector store: {e}")
            raise
    
    def delete_collection(self, collection_name: str):
        """Delete a collection."""
        try:
            self.client.delete_collection(name=collection_name)
            logger.info(f"Deleted collection: {collection_name}")
        except Exception as e:
            logger.error(f"Error deleting collection {collection_name}: {e}")
            raise
    
    def get_collection_stats(self, collection_name: str) -> Dict:
        """Get statistics about a collection."""
        try:
            collection = self.get_or_create_collection(collection_name)
            count = collection.count()
            
            return {
                "name": collection_name,
                "document_count": count
            }
        except Exception as e:
            logger.error(f"Error getting collection stats: {e}")
            return {"name": collection_name, "document_count": 0, "error": str(e)}


# Singleton instance
vector_store_service = VectorStoreService()
