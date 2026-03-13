from low_resource_squad.crew import LowResourceSquadCrew
def run():
    # TEST 1: A simple query. The Manager should route this to the local 'edge_processor' (Ollama)
    simple_query = "who is the prime minister of India?"
    
    # TEST 2: A complex, multi-layered creative query. The Manager should route this to the 'deep_thinker' (Groq)
    complex_query = "Brainstorm 10 slang-heavy Hindi usernames for a chaotic, desi vlog-style Instagram account focused on engineering college culture, and outline a 3-week content strategy to maximize early engagement."
    
    print("--- RUNNING ROUTER TEST ---")
    
    # Swap out 'simple_query' with 'complex_query' to watch the Manager make different decisions
    
    inputs = {
        'query': simple_query
    }
   
    result = LowResourceSquadCrew().crew().kickoff(inputs=inputs)
    
    print("\n######################")
    print("FINAL OUTPUT")
    print("######################")
    print(result)

if __name__ == "__main__":
    run()