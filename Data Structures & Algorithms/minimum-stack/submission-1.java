class MinStack {

    ArrayList<Integer> stack;
    int size = 0;
    public MinStack() {

        this.stack = new ArrayList<>();

    }
    
    public void push(int val) {
        
        size++;
        stack.add(val);

    }
    
    public void pop() {
        
        
        stack.remove(size - 1);
        size--;
        

    }
    
    public int top() {
        
        
        return stack.get(size - 1);
        
       
    }
    
    public int getMin() {
        
        return Collections.min(stack);  

    }
}
