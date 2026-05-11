from agents import build_scrape_agent,build_search_agent,writer_chain,critic_chain
def run_research_pipeline(topic:str):
    state={}
    #search agent working 
    print("\n"+" ="*50)
    print("step1:search agent is working")
    print("\n"+" ="*50)
    search_agent=build_search_agent()
    search_result=search_agent.invoke({
        "messages":[{"role":"user","content":f"find recent and reliable information on the topic: {topic}"}]

    }
    )
    state["search_result"]=search_result['messages'][-1].content
    print("\n search results: " + state["search_result"])

    #scrape agent working
    print("\n"+" ="*50)
    print("step2:scrape agent is working")
    print("\n"+" ="*50)
    scrape_agent=build_scrape_agent()
    scrape_result=scrape_agent.invoke({
        "messages":[{"role":"user","content":f"based on following {topic} pick most reliable urls and scrape information from the following URLs: {state['search_result'][:800]}"}]
    })
    state["scrape_result"]=scrape_result['messages'][-1].content
    print("\n scrape results: " + state["scrape_result"])


    #writer chain working
    print("\n"+" ="*50) 
    print("step3:writer chain is working")
    print("\n"+" ="*50)
    writer_result=writer_chain.invoke({
        "topic":topic,
        "research":state["scrape_result"]
    })

    state["writer_result"]=writer_result
    print("\n writer result: " + state["writer_result"])

    #critic chain working
    print("\n"+" ="*50)
    print("step4:critic chain is working")      
    print("\n"+" ="*50)
    critic_result=critic_chain.invoke({
        "report":state["writer_result"]
    })
    state["critic_result"]=critic_result
    print("\n critic result: " + state["critic_result"])
    

if __name__=="__main__":
    topic=input("Enter a research topic: ")
    final_state=run_research_pipeline(topic)