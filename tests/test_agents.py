"""Unit tests for agents."""
import pytest
from unittest.mock import Mock, patch
from agents.news_agent import NewsAgent
from agents.fundamental_agent import FundamentalAgent
from config.settings import APIConfig
from langchain_aws import ChatBedrock

@pytest.fixture
def mock_api_config():
    return APIConfig(
        aws_access_key="test_key",
        aws_secret_key="test_secret",
        aws_region="us-east-1",
        bedrock_model_id="anthropic.claude-3-haiku-20240307-v1:0",
        tavily_api_key="test_tavily"
    )

class TestNewsAgent:
    """Test cases for NewsAgent."""

    def test_initialization(self, mock_api_config):
        """Test agent initialization."""
        agent = NewsAgent(mock_api_config)
        assert agent.name == "news_agent"
        assert isinstance(agent.model, ChatBedrock)
        assert agent.model.model_id == "anthropic.claude-3-haiku-20240307-v1:0"

    def test_get_tools(self, mock_api_config):
        """Test tool retrieval."""
        agent = NewsAgent(mock_api_config)
        tools = agent.get_tools()
        assert len(tools) > 0

    def test_get_prompt(self, mock_api_config):
        """Test prompt generation."""
        agent = NewsAgent(mock_api_config)
        prompt = agent.get_prompt()
        assert "news agent" in prompt.lower()
        assert "instructions" in prompt.lower()

class TestFundamentalAgent:
    """Test cases for FundamentalAgent."""

    def test_initialization(self, mock_api_config):
        """Test agent initialization."""
        agent = FundamentalAgent(mock_api_config)
        assert agent.name == "fundamental_agent"
        assert isinstance(agent.model, ChatBedrock)

    def test_get_tools(self, mock_api_config):
        """Test tool retrieval."""
        agent = FundamentalAgent(mock_api_config)
        tools = agent.get_tools()
        assert len(tools) >= 2  # Should have at least 2 tools

    def test_get_prompt(self, mock_api_config):
        """Test prompt generation."""
        agent = FundamentalAgent(mock_api_config)
        prompt = agent.get_prompt()
        assert "fundamental analysis" in prompt.lower()
        assert "financial health" in prompt.lower()

if __name__ == "__main__":
    pytest.main([__file__])
