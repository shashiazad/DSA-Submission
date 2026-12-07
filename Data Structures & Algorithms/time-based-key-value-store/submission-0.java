class TimeMap {

    Map<String, List<Pair>> mp;

    class Pair{
        String val;
        int timestamp;

        Pair(String val, int timestamp){
            this.val = val;
            this.timestamp = timestamp;
        }
    }

    public TimeMap() {
        mp = new HashMap<>();
    }
    
    public void set(String key, String value, int timestamp) {
        mp.putIfAbsent(key, new ArrayList<>());
        mp.get(key).add(new Pair(value, timestamp));
    }
    
    public String get(String key, int timestamp) {
        if(!mp.containsKey(key)){
            return "";
        }
        String res = "";
        List<Pair> values = mp.get(key);
        int l = 0, r = values.size() - 1;
        while(l <= r){
            int m = l + (r - l) / 2;
            if(values.get(m).timestamp <= timestamp){
                res = values.get(m).val;
                l = m + 1;
            }else{
                r = m - 1;
            }
        }
        return res;
    }
}
