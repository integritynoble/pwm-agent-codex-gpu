def test_agent_spec_valid():
    import pwm_agent_codex_gpu as pkg
    from pwm_agent_core import AgentSpec
    assert isinstance(pkg.AGENT, AgentSpec)
    assert pkg.AGENT.name == "codex"
    assert pkg.AGENT.capabilities == ("compute-providers",)
