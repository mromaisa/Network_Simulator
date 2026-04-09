!#/bin/bash

# We shall be creating nodes that are actually processes running in the background and opens their listenig port and recieves traffic from the script sender.py

# We shall be creating 5 nodes in the background and each node will be listening on a different port
declare -A NODES_ARRAY
for i in {1..5};
do
    PORT_ASSIGNED=$(( 500 + i));
    NODES_ARRAY[NODE_$i]=$PORT_ASSIGNED
    # We shall be creating a node that listens on the assigned port and logs the traffic received from that node 
done;

for nodes in ${!NODES_ARRAY[@]};
do
    python3 node_listener_port.py $nodes ${NODES_ARRAY[$nodes]} &
done;