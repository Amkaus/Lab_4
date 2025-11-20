from behavioral.strategy.payment_strategy import test_strategy
from behavioral.chain_of_responsibility.logger_chain import test_chain_of_responsibility
from behavioral.iterator.book_iterator import test_iterator
from structural.proxy.image_proxy import test_proxy
from structural.bridge.device_bridge import test_bridge
from structural.adapter.media_adapter import test_adapter

def main():
    test_strategy()
    test_chain_of_responsibility()
    test_iterator()

    test_proxy()
    test_bridge()
    test_adapter()

if __name__ == "__main__":
    main()