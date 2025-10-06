from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.cachehierarchies.classic.no_cache import NoCache
from gem5.components.memory.single_channel import SingleChannelDDR3_1600
from gem5.components.processors.cpu_types import CPUTypes
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.isas import ISA
from gem5.resources.resource import obtain_resource
from gem5.simulate.simulator import Simulator

cache = NoCache()
mem   = SingleChannelDDR3_1600("1GiB")
cpu   = SimpleProcessor(cpu_type=CPUTypes.ATOMIC, num_cores=1, isa=ISA.X86)

board = SimpleBoard(clk_freq="3GHz", processor=cpu, memory=mem, cache_hierarchy=cache)
binary = obtain_resource("x86-hello64-static")
board.set_se_binary_workload(binary)

sim = Simulator(board=board)
sim.run()
