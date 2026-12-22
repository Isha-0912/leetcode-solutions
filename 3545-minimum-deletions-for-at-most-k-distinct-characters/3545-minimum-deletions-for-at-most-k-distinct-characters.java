class Solution {
    public int minDeletion(String s, int k) {
        Map<Character,Integer> map = new HashMap<>();
        int n = s.length();
        for(char ch:s.toCharArray()){
            map.put(ch,map.getOrDefault(ch,0)+1);
        }
        int d = map.size() - k;
        if(d<=0)return 0;
        int sum = 0;
        sum = map.values().stream().sorted().limit(d).mapToInt(Integer::intValue).sum();
        return sum;
        
    }
}