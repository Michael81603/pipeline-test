const addition = require('./addition');

test('2 + 3 = 5', () => {
    expect(addition(2, 3)).toBe(5);
});

test('0 + 0 = 0', () => {
    expect(addition(0, 0)).toBe(0);
});