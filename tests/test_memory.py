"""
Unit Tests for Conversation Memory.
"""

from src.memory.conversation import ConversationMemory

def test_conversation_memory_history():
    mem = ConversationMemory(max_turns=3)
    mem.add_message("user", "Hello doctor")
    mem.add_message("assistant", "Hello! How can I help you today?")
    
    context = mem.get_context_window()
    assert len(context) == 2
    assert context[0]["content"] == "Hello doctor"

def test_export_formats():
    mem = ConversationMemory()
    mem.add_message("user", "What is GERD?")
    mem.add_message("assistant", "GERD is acid reflux.")
    
    json_export = mem.export_as_json()
    md_export = mem.export_as_markdown()
    
    assert "session_id" in json_export
    assert "# MedAssist AI Healthcare Chat Transcript" in md_export
