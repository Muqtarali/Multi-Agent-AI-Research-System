from agents import build_search_agent,build_reader_agent,writer_chain,critic_chain


def run_reserch_pipline(topic:str)->dict:

    state={}
    
    #step 1 search agent working
    print("\n"+"="*50)
    print("step 1= search agent is working")
    print("\n"+"="*50)

    search_agent=build_search_agent()

    search_results=search_agent.invoke({
        "messages":[('user', f"Find recent, reliable and detailed information about: {topic}")]
        })
    
    state["search_results"] = search_results['messages'][-1].content

    print("\n search result",state["search_results"])

    # step 2
    print("\n"+"="*50)
    print("step 2= Reader agent is scraping top resource....")
    print("\n"+"="*50)

    reader_agent=build_reader_agent()

    reader_agent=reader_agent.invoke({
        'messages':[("user",
            f"based on tje following result about '{topic},"
            f"pick the most relavent URl and scrape it for deeper content.\n\n"
            f"Search Result.\n{state['search_results'][:800]}")]
    })

    state['scraped_content']=reader_agent['messages'][-1].content

    
    print("\nscraped content: \n", state['scraped_content'])

    # step 3 writer_chain
    print("\n"+"="*50)
    print("step3=  Writer is drafting the report ...")
    print("\n"+"="*50)

    research_combine = (
                f"Search Result:\n{state['search_results']}\n\n"
                f"Detailed scraped content:\n{state['scraped_content']}"
            )

    report=writer_chain.invoke({
        'topic':topic,
        'research':research_combine
    })

    state['report']=report

    print("\n Final Report\n",state['report'])


    #critic report 

    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report ")
    print("="*50)

    feed_back=critic_chain.invoke({
        "report":state['report']
    })

    state['feed_back']=feed_back

    print("\n critic report \n", state['feed_back'])

    return state


if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_reserch_pipline(topic)


    
    


