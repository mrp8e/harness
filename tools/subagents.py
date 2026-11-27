


def spawn_subagent(query, running_limit, depth):
    #basically like the normal agent loop i guess with another client and all that and a modified list of tools 
    #also depth argument which keeps track of the depth of subagents normal agent loop start with 1 and if something calls the spawn_subagent passes its own depth + 1 
    depth = depth


#also when we spawn a subagent we might need to give ability to parent ti kill its subagent f? but subagent needs to hold something to its parent doesnt terminate when it doesnt call a new tool? like a modification to the return condition instead of just checking for tools in the message it also checks a condition thats set to false inside a while loop which checks if the client of the subagent is true

#proabaly make a function with which a subagent gives a message to its orchestrator and other way around to add additional context to the subagent if it comes available to the orchestrator, then either have a queue or append message to the next response by 

#think about how comminication is handled maybe via a unique id then there is a hashtable which matches client to the id?
#or we restrict communication only to upper and lower and pass the upper client as parameter then call another function inside the spawn subagent which passes the client of the subagent to the upper one??

