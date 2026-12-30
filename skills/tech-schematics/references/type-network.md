# Network diagram

**Best for:** machines and the links between them: a laboratory network, a deployment, the buses of a rack, a test bench.

**Not for:** what the software does on these machines: draw a block diagram or a sequence diagram.

## Grid

- **One level every 90.** A node is 140 by 50.
- **The way to the outside is at the top.** Machines of one level are 220 apart.
- **A zone is a dashed frame** around the nodes of one network, 15 from the nodes.

## How to draw each thing

| Thing | How |
| --- | --- |
| A node | A rectangle with its name in bold and its address or its role under it. |
| What a node is | A tint, with a key: for example network equipment, machine, outside. |
| The outside | A rectangle with round ends (`rx` is half its height). |
| A link | A line (`ts-wire`) without an arrow, because data goes both ways. Its speed or its kind is beside it, in `ts-small`. |
| A zone | A rectangle of class `ts-ref`, with its name and its range at the top left. |

## Rules that keep it true

- **Use the real names and addresses,** or none. Never invent an address. Do not show a secret, a password or a public address that the user did not give for the figure.
- **One line is one link.** If two machines have two links, draw two lines.
- **Say what a line is** when there are several kinds: Ethernet, USB, serial. Use a line style and the key.

## Order of the drawing

1. Zones.
2. Links.
3. Nodes, from the top.
4. The key.

## Anti-patterns

- A star of 20 identical machines: draw three and write "17 more".
- Links that go through a node.
- A cloud shape, a picture of a server: a box with a name is clearer.

## Check list

1. Each link ends on two nodes.
2. Each node has a name, and its address if the user gave it.
3. Each zone holds the right nodes.

## Example

- `assets/example-network-lab.svg`: a router, a switch, three machines and one zone.
  Its caption: "**Figure 1.** Network of a test laboratory. The dashed frame is one network."
