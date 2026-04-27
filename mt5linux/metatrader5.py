try:
    import rpyc
except Exception:
    pass

class MetaTrader5(object):
    """MetaTrader5"""

    def __init__(self, host='localhost', port=18812, timeout=300):
        pass

    def __del__(self):
        pass

    def initialize(self, *args, **kwargs):
        pass

    def login(self, *args, **kwargs):
        pass

    def shutdown(self, *args, **kwargs):
        pass

    def version(self, *args, **kwargs):
        pass

    def last_error(self, *args, **kwargs):
        pass

    def account_info(self, *args, **kwargs):
        pass

    def terminal_info(self, *args, **kwargs):
        pass

    def symbols_total(self, *args, **kwargs):
        pass

    def symbols_get(self, *args, **kwargs):
        pass

    def symbol_info(self, *args, **kwargs):
        pass

    def symbol_info_tick(self, *args, **kwargs):
        pass

    def symbol_select(self, *args, **kwargs):
        pass

    def market_book_add(self, *args, **kwargs):
        pass

    def market_book_get(self, *args, **kwargs):
        pass

    def market_book_release(self, symbol):
        pass

    def copy_rates_from(self, symbol, timeframe, date_from, count):
        pass

    def copy_rates_from_pos(self, symbol, timeframe, start_pos, count):
        pass

    def copy_rates_range(self, symbol, timeframe, date_from, date_to):
        pass

    def copy_ticks_from(self, symbol, date_from, count, flags):
        pass

    def copy_ticks_range(self, symbol, date_from, date_to, flags):
        pass

    def orders_total(self, *args, **kwargs):
        pass

    def orders_get(self, *args, **kwargs):
        pass

    def order_calc_margin(self, *args, **kwargs):
        pass

    def order_calc_profit(self, *args, **kwargs):
        pass

    def order_check(self, *args, **kwargs):
        pass

    def order_send(self, request):
        pass

    def positions_total(self, *args, **kwargs):
        pass

    def positions_get(self, *args, **kwargs):
        pass

    def history_orders_total(self, date_from, date_to):
        pass

    def history_orders_get(self, *args, **kwargs):
        pass

    def history_deals_total(self, date_from, date_to):
        pass

    def history_deals_get(self, *args, **kwargs):
        pass

    def eval(self, command: str):
        pass

    def execute(self, command: str):
        pass
