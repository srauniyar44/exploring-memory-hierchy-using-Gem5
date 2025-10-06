import argparse
from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.cachehierarchies.classic.private_l1_shared_l2_cache_hierarchy import PrivateL1SharedL2CacheHierarchy
from gem5.components.memory.single_channel import SingleChannelDDR3_1600
from gem5.components.processors.cpu_types import CPUTypes
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.isas import ISA
from gem5.resources.resource import obtain_resource
from gem5.simulate.simulator import Simulator

p = argparse.ArgumentParser()
p.add_argument("--l1i", default="32KiB")
p.add_argument("--l1d", default="32KiB")
p.add_argument("--l2",  default="1MiB")
p.add_argument("--l1i_assoc", type=int, default=8)
p.add_argument("--l1d_assoc", type=int, default=8)
p.add_argument("--l2_assoc",  type=int, default=16)
p.add_argument("--cpu", choices=["ATOMIC","TIMING","O3"], default="TIMING")
args = p.parse_args()

cache = PrivateL1SharedL2CacheHierarchy(
    l1i_size=args.l1i, l1d_size=args.l1d, l2_size=args.l2,
    l1i_assoc=args.l1i_assoc, l1d_assoc=args.l1d_assoc, l2_assoc=args.l2_assoc
)

mem = SingleChannelDDR3_1600("1GiB")
cpu_map = {"ATOMIC": CPUTypes.ATOMIC, "TIMING": CPUTypes.TIMING, "O3": CPUTypes.O3}
proc = SimpleProcessor(cpu_type=cpu_map[args.cpu], num_cores=1, isa=ISA.X86)
board = SimpleBoard(clk_freq="3GHz", processor=proc, memory=mem, cache_hierarchy=cache)

binary = obtain_resource("x86-hello64-static")
board.set_se_binary_workload(binary)

sim = Simulator(board=board)
sim.run()
