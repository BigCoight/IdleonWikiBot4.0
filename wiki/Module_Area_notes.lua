-- The wiki's notes on the areas (Data:Area Notes), parsed. Module:Area loads this
-- with mw.loadData, which runs it once per page and keeps what it returns, so a
-- page drawing many areas reads the notes page once.

return require('Module:Notes').read('Data:Area Notes', 'TableNote')
